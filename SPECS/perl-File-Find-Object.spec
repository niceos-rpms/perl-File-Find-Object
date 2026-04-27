Name:           perl-File-Find-Object
Version:        0.3.9
Release:        1%{?dist}
Summary:        Object oriented File::Find replacement
Summary(ru):    OO-замена File::Find с итератором

License:        GPL-2.0-or-later OR Artistic-2.0
URL:            https://metacpan.org/release/File-Find-Object
Source0:        https://www.cpan.org/modules/by-module/File/File-Find-Object-%{version}.tar.gz

# RU: Мета-информация НАЙС.ОС (обязательные поля).
# EN: NiceOS metadata (mandatory fields).
Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

BuildRequires:  coreutils
BuildRequires:  make
BuildRequires:  perl
BuildRequires:  perl(ExtUtils::MakeMaker) >= 6.76
BuildRequires:  perl(blib)
BuildRequires:  perl(Carp)
BuildRequires:  perl(Class::XSAccessor)
BuildRequires:  perl(Fcntl)
BuildRequires:  perl(File::Path)
BuildRequires:  perl(File::Spec)
BuildRequires:  perl(File::TreeCreate)
BuildRequires:  perl(integer)
BuildRequires:  perl(IO::Handle)
BuildRequires:  perl(IPC::Open3)
BuildRequires:  perl(lib)
BuildRequires:  perl(List::Util)
BuildRequires:  perl(parent)
BuildRequires:  perl(strict)
BuildRequires:  perl(Test::File) >= 1.993
BuildRequires:  perl(Test::More) >= 0.88
BuildRequires:  perl(warnings)

%description
File::Find::Object does the same job as File::Find, but in an object-oriented
style using an iterator interface. This makes it practical to perform multiple
directory traversals in the same application and to consume results step by step
as needed by the program flow.

%description -l ru
File::Find::Object выполняет ту же задачу, что и File::Find, но делает это в
объектно-ориентированном стиле и через итератор. Это позволяет удобно вести
несколько обходов файловой системы параллельно и получать следующий результат
тогда, когда это нужно приложению.

%prep
%setup -q -n File-Find-Object-%{version}

# RU: В исходниках пример иногда имеет “лишние” права — нормализуем.
# EN: Upstream example may have odd permissions sometimes — normalize them.
%{__chmod} -c 0644 examples/tree || :

%build
PERL_MM_USE_DEFAULT=1 \
%{__perl} Makefile.PL \
    INSTALLDIRS=vendor \
    NO_PACKLIST=1 \
    NO_PERLLOCAL=1
%make_build

%install
%{__rm} -rf %{buildroot}
%{__make} install DESTDIR=%{buildroot}

%perl_process_packlist
%perl_gen_filelist
%{_fixperms} -c %{buildroot}

%check
%{__make} test

%files -f %{name}.files
%license LICENSE
%doc Changes README.md examples/

%changelog
* Mon Jan 19 2026 NiceOS Team <niceos@ncsgp.ru> - 0.3.9-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
