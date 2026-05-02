Summary:        RootlessKit is a set of tools for running containers without root privileges
Summary(ru):    RootlessKit — набор инструментов для запуска контейнеров без привилегий root
Name:           rootlesskit
Version:        2.3.6
Release:        1%{?dist}
License:        Apache-2.0
URL:            https://github.com/rootless-containers/rootlesskit
Source0:        https://github.com/rootless-containers/rootlesskit/archive/refs/tags/v%{version}.tar.gz#%{name}-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  git
BuildRequires:  go

Requires:       fuse
Requires:       libslirp
Requires:       slirp4netns

Conflicts:      docker-rootless < 27.3.0-1

%description
RootlessKit is a set of tools for running containers without root privileges. It
enables process isolation and resource management in an unprivileged
environment, improving security and simplifying administration. RootlessKit is
used by projects such as Docker (rootless mode) and Podman to provide safer and
more efficient container execution.

%description -l ru
RootlessKit — набор инструментов для запуска контейнеров без привилегий root. Он
позволяет изолировать процессы и управлять ресурсами в среде с ограниченными
правами, повышая безопасность и упрощая администрирование. RootlessKit
используется, в частности, для rootless-режима Docker и в экосистеме Podman.

%prep
%autosetup -Sgit -p1

%build
export GOPROXY=direct
export GOSUMDB=off
export GOPATH="${PWD}"
export GO111MODULE=on
go env -w GO111MODULE=on
go env -w GOSUMDB=off

%make_build

%install
export BINDIR=%{_bindir}
%make_install

%files
%defattr(-,root,root,-)
%{_bindir}/%{name}
%{_bindir}/%{name}-docker-proxy
%{_bindir}/rootlessctl

%changelog
* Sat May 02 2026 NiceOS Team <support@niceos.ru> - 2.3.6-1
- EN: - Update rootlesskit from 2.3.5 to 2.3.6.
- Upstream release notes indicate a dependency bump of github.com/containernetworking/plugins to v1.9.0.
- No explicit breaking changes or security fixes were announced upstream in the available notes.
- RU: - Обновление rootlesskit с 2.3.5 до 2.3.6.
- В upstream release notes зафиксировано обновление зависимости github.com/containernetworking/plugins до v1.9.0.
- В доступных примечаниях к релизу не указаны явные несовместимости или security-fix.


* Sat Jan 10 2026 NiceOS Team <niceos@ncsgp.ru> - 2.3.5-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
