%undefine _debugsource_packages

Name:           cosmic-comp
Version:        1.12.0
#define beta beta.7
Release:        %{?beta:0.%{beta}.}2
Summary:        Compositor for the COSMIC DE
License:        GPL-3.0-only
Group:          Desktop/COSMIC
URL:            https://github.com/pop-os/cosmic-comp
Source0:        https://github.com/pop-os/cosmic-comp/archive/epoch-%{version}%{?beta:-%{beta}}/%{name}-epoch-%{version}%{?beta:-%{beta}}.tar.gz
Source1:        vendor.tar.xz
Source2:        cargo_config
# Based on:
# Switch from libdisplay-info-rs to fork that supporting 0.4.0. Patch from Arch Linux.
# https://gitlab.archlinux.org/archlinux/packaging/packages/cosmic-comp/-/blob/main/switch_to_libdisplay-info-rs_0.4.0_fork.patch
Patch0:		fix-build-with-libdisplay-info-0.4.0.patch

BuildRequires:  rust-packaging
BuildRequires:  make
BuildRequires:  just
BuildRequires:  pkgconfig
BuildRequires:  rust >= 1.80
BuildRequires:  pkgconfig(egl)
BuildRequires:  pkgconfig(fontconfig)
BuildRequires:  pkgconfig(gbm)
BuildRequires:  pkgconfig(libinput)
BuildRequires:  pkgconfig(libseat)
BuildRequires:  pkgconfig(libudev)
BuildRequires:  pkgconfig(libdisplay-info)
BuildRequires:  pkgconfig(pixman-1)
BuildRequires:  pkgconfig(systemd)
BuildRequires:  pkgconfig(wayland-client)
BuildRequires:  pkgconfig(xcb)
BuildRequires:  pkgconfig(xkbcommon)

%description
%{summary}.

%prep
%autosetup -n %{name}-epoch-%{version}%{?beta:-%{beta}} -a1 -p1
mkdir .cargo
cp %{SOURCE2} .cargo/config

%build
just build-release

%install
just rootdir=%{buildroot} prefix=%{_prefix} install
install -d %{buildroot}%{_sysconfdir}/%{name}

%files
%license LICENSE
%{_bindir}/%{name}
%{_sysconfdir}/%{name}
%{_datadir}/cosmic
