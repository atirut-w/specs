Name:           binutils-z80-unknown-none-elf
Version:        2.44.90
Release:        1%{?dist}
Summary:        A GNU collection of binary utilities for z80-unknown-none-elf target

License:        GPLv3+
URL:            https://www.gnu.org/software/binutils/
Source0:        https://sourceware.org/pub/binutils/snapshots/binutils-%{version}.tar.xz

BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  texinfo
BuildRequires:  flex
BuildRequires:  bison
BuildRequires:  zlib-devel
BuildRequires:  gmp-devel
BuildRequires:  mpfr-devel
BuildRequires:  perl
BuildRequires:  gettext

%description
Binutils is a collection of binary utilities for the z80-unknown-none-elf target,
including as (assembler), ld (linker), ar, ranlib, nm, objdump, objcopy, and
other tools for working with Z80 binary files.

%prep
%autosetup -n binutils-%{version}

%build
mkdir build
cd build
mkdir -p gas/doc
../configure \
    --target=z80-unknown-none-elf \
    --prefix=%{_prefix} \
    --libdir=%{_libdir} \
    --mandir=%{_mandir} \
    --infodir=%{_infodir} \
    --disable-nls \
    --disable-werror \
    --with-system-zlib

make %{?_smp_mflags}

%install
cd build
make install DESTDIR=%{buildroot}

# Remove unnecessary files
rm -f %{buildroot}%{_infodir}/dir
rm -rf %{buildroot}%{_datadir}/locale

# Remove upstream-installed global info pages and bfd plugin so this
# cross-target package can co-install with distribution 'binutils'.
# We remove both plain and compressed variants (e.g. .info and .info.gz).
rm -f %{buildroot}%{_libdir}/bfd-plugins/libdep.so
rm -f %{buildroot}%{_infodir}/as.info*
rm -f %{buildroot}%{_infodir}/bfd.info*
rm -f %{buildroot}%{_infodir}/binutils.info*
rm -f %{buildroot}%{_infodir}/ctf-spec.info*
rm -f %{buildroot}%{_infodir}/gprof.info*
rm -f %{buildroot}%{_infodir}/ld.info*
rm -f %{buildroot}%{_infodir}/ldint.info*
rm -f %{buildroot}%{_infodir}/sframe-spec.info*

%files
%license COPYING COPYING3 COPYING3.LIB COPYING.LIB
%doc README
%{_bindir}/z80-unknown-none-elf-*
%{_prefix}/z80-unknown-none-elf/
%{_mandir}/man1/z80-unknown-none-elf-*.1*
%exclude %{_infodir}/dir

%changelog
* Tue Nov 11 2025 Builder <builder@localhost> - %{version}-%{release}
- Initial build for z80-unknown-none-elf target
