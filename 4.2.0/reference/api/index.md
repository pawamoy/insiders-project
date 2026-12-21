# insiders

insiders package.

Manage your Insiders projects.

Classes:

- **`Account`** –

  An account.
- **`Backlog`** –

  Backlog of issues.
- **`Beneficiary`** –

  A sponsorship beneficiary: a user, grant bit, and optional org.
- **`CommandBacklog`** –

  Command to list the backlog of issues.
- **`CommandIndex`** –

  Command to manage the local index.
- **`CommandIndexAdd`** –

  Command to add a repository to the watched repositories.
- **`CommandIndexList`** –

  Command to list the watched repositories.
- **`CommandIndexLogs`** –

  Command to show the server logs.
- **`CommandIndexRemove`** –

  Command to remove a repository and its distributions (if served locally).
- **`CommandIndexStart`** –

  Command to start the server.
- **`CommandIndexStatus`** –

  Command to show the server status.
- **`CommandIndexStop`** –

  Command to stop the server.
- **`CommandIndexUpdate`** –

  Command to update watched projects.
- **`CommandMain`** –

  Command to manage your Insiders projects.
- **`CommandProject`** –

  Command to manage projects on GitHub and locally.
- **`CommandProjectCheck`** –

  Command to check GitHub projects.
- **`CommandProjectCreate`** –

  Command to create public/insiders repositories.
- **`CommandProjectPyPIRegister`** –

  Command to register a project name on PyPI.
- **`CommandSponsors`** –

  Command to manage sponsors.
- **`CommandSponsorsList`** –

  Command to list sponsors.
- **`CommandSponsorsShow`** –

  Command to show a user's benefits and linked sponsorships.
- **`CommandSponsorsTeamList`** –

  Command to list team memberships.
- **`CommandSponsorsTeamSync`** –

  Command to sync team memberships with current sponsors.
- **`Config`** –

  Configuration for the insiders project.
- **`GitHub`** –

  GitHub client.
- **`Index`** –

  Index of repositories.
- **`Issue`** –

  An issue or pull request.
- **`Polar`** –

  Polar client.
- **`Sponsors`** –

  Wrapper class for sponsorships.
- **`Sponsorship`** –

  A sponsorship.
- **`Unset`** –

  A sentinel value for unset configuration options.

Functions:

- **`config_field`** –

  Get a dataclass field with a TOML key.
- **`get_backlog`** –

  Get the backlog.
- **`main`** –

  Run the main program.
- **`new_public_and_insiders_github_projects`** –

  Create a new Insiders project on GitHub (public and private repositories).
- **`print_backlog`** –

  Print the backlog.
- **`print_sponsors`** –

  Print users' benefits or sponsorships and their beneficiaries.
- **`reserve_pypi`** –

  Reserve a name on PyPI.
- **`update_numbers_file`** –

  Update the file storing sponsorship numbers.
- **`update_sponsors_file`** –

  Update the file storing sponsors info.

Attributes:

- **`DEFAULT_CONF_DIR`** (`Path`) –

  The default configuration directory.
- **`DEFAULT_CONF_PATH`** (`Path`) –

  The default configuration file path.
- **`DEFAULT_DIST_DIR`** (`Path`) –

  The default index distributions directory
- **`DEFAULT_INDEX_PASSWORD`** (`str`) –

  The default index password.
- **`DEFAULT_INDEX_URL`** (`str`) –

  The default index URL.
- **`DEFAULT_INDEX_USERNAME`** (`str`) –

  The default index username.
- **`DEFAULT_PORT`** (`int`) –

  The default index port.
- **`DEFAULT_REPO_DIR`** (`Path`) –

  The default Git repository (clones) cache directory.
- **`SponsorshipPlatform`** (`TypeAlias`) –

  The supported sponsorship platforms.

## DEFAULT\_CONF\_DIR

```
DEFAULT_CONF_DIR: Path = Path(user_config_dir(_APP_NAME))
```

The default configuration directory.

## DEFAULT\_CONF\_PATH

```
DEFAULT_CONF_PATH: Path = DEFAULT_CONF_DIR / "insiders.toml"
```

The default configuration file path.

## DEFAULT\_DIST\_DIR

```
DEFAULT_DIST_DIR: Path = Path(
    user_data_dir(_APP_NAME, _APP_AUTHOR)
)
```

The default index distributions directory

## DEFAULT\_INDEX\_PASSWORD

```
DEFAULT_INDEX_PASSWORD: str = ''
```

The default index password.

## DEFAULT\_INDEX\_URL

```
DEFAULT_INDEX_URL: str = f'http://localhost:{DEFAULT_PORT}'
```

The default index URL.

## DEFAULT\_INDEX\_USERNAME

```
DEFAULT_INDEX_USERNAME: str = ''
```

The default index username.

## DEFAULT\_PORT

```
DEFAULT_PORT: int = 31411
```

The default index port.

## DEFAULT\_REPO\_DIR

```
DEFAULT_REPO_DIR: Path = Path(
    user_cache_dir(_APP_NAME, _APP_AUTHOR)
)
```

The default Git repository (clones) cache directory.

## SponsorshipPlatform

```
SponsorshipPlatform: TypeAlias = Literal['github', 'polar']
```

The supported sponsorship platforms.

## Account

```
Account(
    *,
    name: str,
    image: str | None = None,
    url: str | None = None,
    platform: SponsorshipPlatform,
    is_org: bool = False,
    sponsorships: list[Sponsorship] = list(),
    included: bool = False,
    excluded: bool = False,
)
```

An account.

Attributes:

- **`direct_sponsor`** (`bool`) –

  Return whether the account is a direct sponsor.
- **`excluded`** (`bool`) –

  Indicates if the account is excluded from the sponsors list.
- **`highest_tier`** (`int`) –

  Return the highest tier amount.
- **`image`** (`str | None`) –

  The image URL of the account.
- **`included`** (`bool`) –

  Indicates if the account is included in the sponsors list.
- **`is_org`** (`bool`) –

  Indicates if the account is an organization.
- **`is_user`** (`bool`) –

  Return whether the account is a user.
- **`name`** (`str`) –

  The name of the account.
- **`platform`** (`SponsorshipPlatform`) –

  The platform of the account.
- **`sponsorships`** (`list[Sponsorship]`) –

  List of sponsorships associated with the account
- **`tier_sum`** (`int`) –

  Return the sum of all tier amounts.
- **`url`** (`str | None`) –

  The URL of the account.

### direct\_sponsor

```
direct_sponsor: bool
```

Return whether the account is a direct sponsor.

### excluded

```
excluded: bool = False
```

Indicates if the account is excluded from the sponsors list.

### highest\_tier

```
highest_tier: int
```

Return the highest tier amount.

### image

```
image: str | None = None
```

The image URL of the account.

### included

```
included: bool = False
```

Indicates if the account is included in the sponsors list.

### is\_org

```
is_org: bool = False
```

Indicates if the account is an organization.

### is\_user

```
is_user: bool
```

Return whether the account is a user.

### name

```
name: str
```

The name of the account.

### platform

```
platform: SponsorshipPlatform
```

The platform of the account.

### sponsorships

```
sponsorships: list[Sponsorship] = field(
    default_factory=list
)
```

List of sponsorships associated with the account

### tier\_sum

```
tier_sum: int
```

Return the sum of all tier amounts.

### url

```
url: str | None = None
```

The URL of the account.

## Backlog

```
Backlog(*, issues: list[Issue] = list())
```

Backlog of issues.

Classes:

- **`SortStrategy`** –

Methods:

- **`sort`** –

  Sort the backlog.

Attributes:

- **`issues`** (`list[Issue]`) –

  A list of issues.

### issues

```
issues: list[Issue] = field(default_factory=list)
```

A list of issues.

### SortStrategy

Methods:

- **`author_sponsorships`** –

  Sort by author sponsorships.
- **`created`** –

  Sort by creation date.
- **`is_pull_request`** –

  Sort by pull request status.
- **`label`** –

  Sort by label presence.
- **`min_author_sponsorships`** –

  Sort by minimum author sponsorships.
- **`min_sponsorships`** –

  Sort by minimum sponsorships.
- **`min_upvoters_sponsorships`** –

  Sort by minimum upvoters sponsorships.
- **`min_upvotes`** –

  Sort by minimum upvotes.
- **`repository`** –

  Sort by repository.
- **`sponsorships`** –

  Sort by sponsorships.
- **`upvoters_sponsorships`** –

  Sort by upvoters sponsorships.
- **`upvotes`** –

  Sort by upvotes.

#### author\_sponsorships

```
author_sponsorships(
    *, reverse: bool = True
) -> Callable[[Issue], int]
```

Sort by author sponsorships.

Parameters:

- ##### **`reverse`**

  (`bool`, default: `True` ) –

  Sort in reverse.

#### created

```
created(*, reverse: bool = False) -> Callable[[Issue], int]
```

Sort by creation date.

Parameters:

- ##### **`reverse`**

  (`bool`, default: `False` ) –

  Sort in reverse.

#### is\_pull\_request

```
is_pull_request(
    *, reverse: bool = True
) -> Callable[[Issue], int]
```

Sort by pull request status.

Parameters:

- ##### **`reverse`**

  (`bool`, default: `True` ) –

  Sort in reverse.

#### label

```
label(
    name: str, *, reverse: bool = True
) -> Callable[[Issue], int]
```

Sort by label presence.

Parameters:

- ##### **`reverse`**

  (`bool`, default: `True` ) –

  Sort in reverse.

#### min\_author\_sponsorships

```
min_author_sponsorships(
    amount: int, *, reverse: bool = True
) -> Callable[[Issue], int]
```

Sort by minimum author sponsorships.

Parameters:

- ##### **`amount`**

  (`int`) –

  Minimum amount.
- ##### **`reverse`**

  (`bool`, default: `True` ) –

  Sort in reverse.

#### min\_sponsorships

```
min_sponsorships(
    amount: int, *, reverse: bool = True
) -> Callable[[Issue], int]
```

Sort by minimum sponsorships.

Parameters:

- ##### **`amount`**

  (`int`) –

  Minimum amount.
- ##### **`reverse`**

  (`bool`, default: `True` ) –

  Sort in reverse.

#### min\_upvoters\_sponsorships

```
min_upvoters_sponsorships(
    amount: int, *, reverse: bool = True
) -> Callable[[Issue], int]
```

Sort by minimum upvoters sponsorships.

Parameters:

- ##### **`amount`**

  (`int`) –

  Minimum amount.
- ##### **`reverse`**

  (`bool`, default: `True` ) –

  Sort in reverse.

#### min\_upvotes

```
min_upvotes(
    amount: int, *, reverse: bool = True
) -> Callable[[Issue], int]
```

Sort by minimum upvotes.

Parameters:

- ##### **`amount`**

  (`int`) –

  Minimum amount.
- ##### **`reverse`**

  (`bool`, default: `True` ) –

  Sort in reverse.

#### repository

```
repository(
    name: str, *, reverse: bool = True
) -> Callable[[Issue], int]
```

Sort by repository.

Parameters:

- ##### **`reverse`**

  (`bool`, default: `True` ) –

  Sort in reverse.

#### sponsorships

```
sponsorships(
    *, reverse: bool = True
) -> Callable[[Issue], int]
```

Sort by sponsorships.

Parameters:

- ##### **`reverse`**

  (`bool`, default: `True` ) –

  Sort in reverse.

#### upvoters\_sponsorships

```
upvoters_sponsorships(
    *, reverse: bool = True
) -> Callable[[Issue], int]
```

Sort by upvoters sponsorships.

Parameters:

- ##### **`reverse`**

  (`bool`, default: `True` ) –

  Sort in reverse.

#### upvotes

```
upvotes(*, reverse: bool = True) -> Callable[[Issue], int]
```

Sort by upvotes.

Parameters:

- ##### **`reverse`**

  (`bool`, default: `True` ) –

  Sort in reverse.

### sort

```
sort(*strats: Callable[[Issue], Any]) -> None
```

Sort the backlog.

## Beneficiary

```
Beneficiary(*, user: Account, grant: bool | None = None)
```

A sponsorship beneficiary: a user, grant bit, and optional org.

Attributes:

- **`grant`** (`bool | None`) –

  Whether the user is granted access to Insiders (in addition to getting voting power).
- **`user`** (`Account`) –

  The user who benefits from the sponsorship.

### grant

```
grant: bool | None = None
```

Whether the user is granted access to Insiders (in addition to getting voting power).

### user

```
user: Account
```

The user who benefits from the sponsorship.

## CommandBacklog

```
CommandBacklog(
    *,
    backlog_namespaces: list[str],
    issue_labels: dict[str, str] = dict(),
    limit: int = 0,
    sort: list[Callable] = list(),
    public: bool = False,
    polar_token: str = "",
    polar_beneficiaries: dict[str, list[str]] = dict(),
    github_token: str = "",
    github_beneficiaries: dict[str, list[str]] = dict(),
)
```

Command to list the backlog of issues.

Methods:

- **`__call__`** –

  Run the command.

Attributes:

- **`backlog_namespaces`** (`list[str]`) –

  Namespaces to fetch issues from.
- **`github_beneficiaries`** (`dict[str, list[str]]`) –

  Beneficiaries of GitHub sponsors.
- **`github_token`** (`str`) –

  A GitHub token. Recommended scopes: `read:user`.
- **`issue_labels`** (`dict[str, str]`) –

  Issue labels to keep in issues metadata, and how they are represented.
- **`limit`** (`int`) –

  Limit the number of issues to display.
- **`polar_beneficiaries`** (`dict[str, list[str]]`) –

  Beneficiaries of Polar sponsors.
- **`polar_token`** (`str`) –

  A Polar token. Recommended scopes: `user:read`, `issues:read`, `subscriptions:read`.
- **`public`** (`bool`) –

  Only use public sponsorships.
- **`sort`** (`list[Callable]`) –

  Sort strategy.

### backlog\_namespaces

```
backlog_namespaces: list[str]
```

Namespaces to fetch issues from.

### github\_beneficiaries

```
github_beneficiaries: dict[str, list[str]] = field(
    default_factory=dict
)
```

Beneficiaries of GitHub sponsors.

### github\_token

```
github_token: str = ''
```

A GitHub token. Recommended scopes: `read:user`.

### issue\_labels

```
issue_labels: dict[str, str] = field(default_factory=dict)
```

Issue labels to keep in issues metadata, and how they are represented.

### limit

```
limit: int = 0
```

Limit the number of issues to display.

### polar\_beneficiaries

```
polar_beneficiaries: dict[str, list[str]] = field(
    default_factory=dict
)
```

Beneficiaries of Polar sponsors.

### polar\_token

```
polar_token: str = ''
```

A Polar token. Recommended scopes: `user:read`, `issues:read`, `subscriptions:read`.

### public

```
public: bool = False
```

Only use public sponsorships.

### sort

```
sort: list[Callable] = field(default_factory=list)
```

Sort strategy.

### \_\_call\_\_

```
__call__() -> int
```

Run the command.

Returns:

- `int` –

  Return code.

## CommandIndex

```
CommandIndex(
    *,
    subcommand: CommandIndexList
    | CommandIndexAdd
    | CommandIndexRemove
    | CommandIndexUpdate
    | CommandIndexStart
    | CommandIndexStatus
    | CommandIndexStop
    | CommandIndexLogs,
)
```

Command to manage the local index.

Attributes:

- **`subcommand`** (`CommandIndexList | CommandIndexAdd | CommandIndexRemove | CommandIndexUpdate | CommandIndexStart | CommandIndexStatus | CommandIndexStop | CommandIndexLogs`) –

  The selected subcommand.

### subcommand

```
subcommand: (
    CommandIndexList
    | CommandIndexAdd
    | CommandIndexRemove
    | CommandIndexUpdate
    | CommandIndexStart
    | CommandIndexStatus
    | CommandIndexStop
    | CommandIndexLogs
)
```

The selected subcommand.

## CommandIndexAdd

```
CommandIndexAdd(
    *,
    repositories: list[str],
    sources_directory: Path = DEFAULT_REPO_DIR,
    distributions_directory: Path = DEFAULT_DIST_DIR,
    url: str = DEFAULT_INDEX_URL,
    username: str = DEFAULT_INDEX_USERNAME,
    password: str = DEFAULT_INDEX_PASSWORD,
)
```

Command to add a repository to the watched repositories.

Methods:

- **`__call__`** –

  Run the command.

Attributes:

- **`distributions_directory`** (`Path`) –

  Directory where the distributions are stored.
- **`password`** (`str`) –

  Password for index lookups and uploads.
- **`repositories`** (`list[str]`) –

  List of repositories (GitHub namespace/project or Git URL git@host:repo).
- **`sources_directory`** (`Path`) –

  Directory where the sources are stored.
- **`url`** (`str`) –

  URL of the index to upload packages to.
- **`username`** (`str`) –

  Username for index lookups and uploads.

### distributions\_directory

```
distributions_directory: Path = defaults.DEFAULT_DIST_DIR
```

Directory where the distributions are stored.

### password

```
password: str = defaults.DEFAULT_INDEX_PASSWORD
```

Password for index lookups and uploads.

### repositories

```
repositories: list[str]
```

List of repositories (GitHub namespace/project or Git URL git@host:repo).

### sources\_directory

```
sources_directory: Path = defaults.DEFAULT_REPO_DIR
```

Directory where the sources are stored.

### url

```
url: str = defaults.DEFAULT_INDEX_URL
```

URL of the index to upload packages to.

### username

```
username: str = defaults.DEFAULT_INDEX_USERNAME
```

Username for index lookups and uploads.

### \_\_call\_\_

```
__call__() -> int
```

Run the command.

Returns:

- `int` –

  Return code.

## CommandIndexList

```
CommandIndexList(
    *,
    sources_directory: Path = DEFAULT_REPO_DIR,
    distributions_directory: Path = DEFAULT_DIST_DIR,
    dists: bool = False,
    projects: bool = False,
)
```

Command to list the watched repositories.

Methods:

- **`__call__`** –

  Run the command.

Attributes:

- **`distributions_directory`** (`Path`) –

  Directory where the distributions are stored.
- **`dists`** (`bool`) –

  List distributions.
- **`projects`** (`bool`) –

  List projects.
- **`sources_directory`** (`Path`) –

  Directory where the sources are stored.

### distributions\_directory

```
distributions_directory: Path = defaults.DEFAULT_DIST_DIR
```

Directory where the distributions are stored.

### dists

```
dists: bool = False
```

List distributions.

### projects

```
projects: bool = False
```

List projects.

### sources\_directory

```
sources_directory: Path = defaults.DEFAULT_REPO_DIR
```

Directory where the sources are stored.

### \_\_call\_\_

```
__call__() -> int
```

Run the command.

Returns:

- `int` –

  Return code.

## CommandIndexLogs

```
CommandIndexLogs()
```

Command to show the server logs.

Methods:

- **`__call__`** –

  Run the command.

### \_\_call\_\_

```
__call__() -> int
```

Run the command.

Returns:

- `int` –

  Return code.

## CommandIndexRemove

```
CommandIndexRemove(
    *,
    repositories: list[str],
    sources_directory: Path = DEFAULT_REPO_DIR,
    distributions_directory: Path = DEFAULT_DIST_DIR,
)
```

Command to remove a repository and its distributions (if served locally).

Methods:

- **`__call__`** –

  Run the command.

Attributes:

- **`distributions_directory`** (`Path`) –

  Directory where the distributions are stored.
- **`repositories`** (`list[str]`) –

  List of repository names.
- **`sources_directory`** (`Path`) –

  Directory where the sources are stored.

### distributions\_directory

```
distributions_directory: Path = defaults.DEFAULT_DIST_DIR
```

Directory where the distributions are stored.

### repositories

```
repositories: list[str]
```

List of repository names.

### sources\_directory

```
sources_directory: Path = defaults.DEFAULT_REPO_DIR
```

Directory where the sources are stored.

### \_\_call\_\_

```
__call__() -> int
```

Run the command.

Returns:

- `int` –

  Return code.

## CommandIndexStart

```
CommandIndexStart(
    *,
    sources_directory: Path = DEFAULT_REPO_DIR,
    distributions_directory: Path = DEFAULT_DIST_DIR,
    url: str = DEFAULT_INDEX_URL,
    background: bool = False,
    log_path: str | None = None,
)
```

Command to start the server.

Methods:

- **`__call__`** –

  Run the command.

Attributes:

- **`background`** (`bool`) –

  Run the server in the background.
- **`distributions_directory`** (`Path`) –

  Directory where the distributions are stored.
- **`log_path`** (`str | None`) –

  Where to write index server logs.
- **`sources_directory`** (`Path`) –

  Directory where the sources are stored.
- **`url`** (`str`) –

  URL to serve the index at.

### background

```
background: bool = False
```

Run the server in the background.

### distributions\_directory

```
distributions_directory: Path = defaults.DEFAULT_DIST_DIR
```

Directory where the distributions are stored.

### log\_path

```
log_path: str | None = None
```

Where to write index server logs.

### sources\_directory

```
sources_directory: Path = defaults.DEFAULT_REPO_DIR
```

Directory where the sources are stored.

### url

```
url: str = defaults.DEFAULT_INDEX_URL
```

URL to serve the index at.

### \_\_call\_\_

```
__call__() -> int
```

Run the command.

Returns:

- `int` –

  Return code.

## CommandIndexStatus

```
CommandIndexStatus()
```

Command to show the server status.

Methods:

- **`__call__`** –

  Run the command.

### \_\_call\_\_

```
__call__() -> int
```

Run the command.

Returns:

- `int` –

  Return code.

## CommandIndexStop

```
CommandIndexStop()
```

Command to stop the server.

Methods:

- **`__call__`** –

  Run the command.

### \_\_call\_\_

```
__call__() -> int
```

Run the command.

Returns:

- `int` –

  Return code.

## CommandIndexUpdate

```
CommandIndexUpdate(
    *,
    repositories: list[str] = list(),
    sources_directory: Path = DEFAULT_REPO_DIR,
    distributions_directory: Path = DEFAULT_DIST_DIR,
    url: str = DEFAULT_INDEX_URL,
    username: str = DEFAULT_INDEX_USERNAME,
    password: str = DEFAULT_INDEX_PASSWORD,
)
```

Command to update watched projects.

Methods:

- **`__call__`** –

  Run the command.

Attributes:

- **`distributions_directory`** (`Path`) –

  Directory where the distributions are stored.
- **`password`** (`str`) –

  Password for index lookups and uploads.
- **`repositories`** (`list[str]`) –

  List of repository names.
- **`sources_directory`** (`Path`) –

  Directory where the sources are stored.
- **`url`** (`str`) –

  URL of the index to upload packages to.
- **`username`** (`str`) –

  Username for index lookups and uploads.

### distributions\_directory

```
distributions_directory: Path = defaults.DEFAULT_DIST_DIR
```

Directory where the distributions are stored.

### password

```
password: str = defaults.DEFAULT_INDEX_PASSWORD
```

Password for index lookups and uploads.

### repositories

```
repositories: list[str] = field(default_factory=list)
```

List of repository names.

### sources\_directory

```
sources_directory: Path = defaults.DEFAULT_REPO_DIR
```

Directory where the sources are stored.

### url

```
url: str = defaults.DEFAULT_INDEX_URL
```

URL of the index to upload packages to.

### username

```
username: str = defaults.DEFAULT_INDEX_USERNAME
```

Username for index lookups and uploads.

### \_\_call\_\_

```
__call__() -> int
```

Run the command.

Returns:

- `int` –

  Return code.

## CommandMain

```
CommandMain(
    *,
    subcommand: CommandBacklog
    | CommandIndex
    | CommandProject
    | CommandSponsors,
    version: bool = False,
    debug_info: bool = False,
    config: Config = _load_config(),
    log_level: Literal[
        "TRACE",
        "DEBUG",
        "INFO",
        "SUCCESS",
        "WARNING",
        "ERROR",
        "CRITICAL",
    ] = "INFO",
    log_path: str | None = None,
    log_include: tuple[str, ...] = tuple(),
    log_exclude: tuple[str, ...] = tuple(),
    log_downgrade: tuple[str, ...] = tuple(),
)
```

Command to manage your Insiders projects.

Attributes:

- **`config`** (`Config`) –

  Path to the configuration file.
- **`debug_info`** (`bool`) –

  Print debug information.
- **`log_downgrade`** (`tuple[str, ...]`) –

  Downgrade INFO logs to DEBUG for logs originating from these modules/loggers. By default, all dependency logs are downgraded.
- **`log_exclude`** (`tuple[str, ...]`) –

  Exclude logs originating from these modules/loggers. Applied after inclusion. By default, nothing is excluded.
- **`log_include`** (`tuple[str, ...]`) –

  Include logs originating from these modules/loggers. By default, all logs are included.
- **`log_level`** (`Literal['TRACE', 'DEBUG', 'INFO', 'SUCCESS', 'WARNING', 'ERROR', 'CRITICAL']`) –

  Lowest log level to display. Levels below that will be hidden.
- **`log_path`** (`str | None`) –

  Write log messages to this file path.
- **`subcommand`** (`CommandBacklog | CommandIndex | CommandProject | CommandSponsors`) –

  The selected subcommand.
- **`version`** (`bool`) –

  Print the program version and exit.

### config

```
config: Config = field(default_factory=_load_config)
```

Path to the configuration file.

### debug\_info

```
debug_info: bool = False
```

Print debug information.

### log\_downgrade

```
log_downgrade: tuple[str, ...] = field(
    default_factory=tuple
)
```

Downgrade INFO logs to DEBUG for logs originating from these modules/loggers. By default, all dependency logs are downgraded.

### log\_exclude

```
log_exclude: tuple[str, ...] = field(default_factory=tuple)
```

Exclude logs originating from these modules/loggers. Applied after inclusion. By default, nothing is excluded.

### log\_include

```
log_include: tuple[str, ...] = field(default_factory=tuple)
```

Include logs originating from these modules/loggers. By default, all logs are included.

### log\_level

```
log_level: Literal[
    "TRACE",
    "DEBUG",
    "INFO",
    "SUCCESS",
    "WARNING",
    "ERROR",
    "CRITICAL",
] = "INFO"
```

Lowest log level to display. Levels below that will be hidden.

### log\_path

```
log_path: str | None = None
```

Write log messages to this file path.

### subcommand

```
subcommand: (
    CommandBacklog
    | CommandIndex
    | CommandProject
    | CommandSponsors
)
```

The selected subcommand.

### version

```
version: bool = False
```

Print the program version and exit.

## CommandProject

```
CommandProject(
    *,
    subcommand: CommandProjectCreate
    | CommandProjectCheck
    | CommandProjectPyPIRegister,
)
```

Command to manage projects on GitHub and locally.

Attributes:

- **`subcommand`** (`CommandProjectCreate | CommandProjectCheck | CommandProjectPyPIRegister`) –

  The selected subcommand.

### subcommand

```
subcommand: (
    CommandProjectCreate
    | CommandProjectCheck
    | CommandProjectPyPIRegister
)
```

The selected subcommand.

## CommandProjectCheck

```
CommandProjectCheck()
```

Command to check GitHub projects.

Methods:

- **`__call__`** –

  Run the command.

### \_\_call\_\_

```
__call__() -> int
```

Run the command.

Returns:

- `int` –

  Return code.

## CommandProjectCreate

```
CommandProjectCreate(
    *,
    repository: str,
    description: str,
    namespace: str,
    project_directory: Path,
    insiders_repository: str | None = None,
    insiders_namespace: str | None = None,
    insiders_project_directory: Path,
    github_username: str | None = None,
    copier_template: str | None = None,
    copier_template_answers: dict[str, str] | None = None,
    post_creation_command: list[str] | None = None,
    register_on_pypi: bool = False,
    pypi_username: str | None = None,
)
```

Command to create public/insiders repositories.

Methods:

- **`__call__`** –

  Run the command.

Attributes:

- **`copier_template`** (`str | None`) –

  Copier template to generate new projects with.
- **`copier_template_answers`** (`dict[str, str] | None`) –

  Copier template answers to use when generating a project.
- **`description`** (`str`) –

  Shared description.
- **`github_username`** (`str | None`) –

  GitHub username.
- **`insiders_namespace`** (`str | None`) –

  Namespace of the insiders repository.
- **`insiders_project_directory`** (`Path`) –

  Directory in which to clone the insiders repository.
- **`insiders_repository`** (`str | None`) –

  Name of the insiders repository.
- **`namespace`** (`str`) –

  Namespace of the public repository.
- **`post_creation_command`** (`list[str] | None`) –

  Command to run after creating the public repository.
- **`project_directory`** (`Path`) –

  Directory in which to clone the public repository.
- **`pypi_username`** (`str | None`) –

  PyPI username to register the project with.
- **`register_on_pypi`** (`bool`) –

  Whether to register the project on PyPI after creating it.
- **`repository`** (`str`) –

  Name of the public repository.

### copier\_template

```
copier_template: str | None = None
```

Copier template to generate new projects with.

### copier\_template\_answers

```
copier_template_answers: dict[str, str] | None = None
```

Copier template answers to use when generating a project.

### description

```
description: str
```

Shared description.

### github\_username

```
github_username: str | None = None
```

GitHub username.

### insiders\_namespace

```
insiders_namespace: str | None = None
```

Namespace of the insiders repository.

### insiders\_project\_directory

```
insiders_project_directory: Path
```

Directory in which to clone the insiders repository.

### insiders\_repository

```
insiders_repository: str | None = None
```

Name of the insiders repository.

### namespace

```
namespace: str
```

Namespace of the public repository.

### post\_creation\_command

```
post_creation_command: list[str] | None = None
```

Command to run after creating the public repository.

### project\_directory

```
project_directory: Path
```

Directory in which to clone the public repository.

### pypi\_username

```
pypi_username: str | None = None
```

PyPI username to register the project with.

### register\_on\_pypi

```
register_on_pypi: bool = False
```

Whether to register the project on PyPI after creating it.

### repository

```
repository: str
```

Name of the public repository.

### \_\_call\_\_

```
__call__() -> int
```

Run the command.

Returns:

- `int` –

  Return code.

## CommandProjectPyPIRegister

```
CommandProjectPyPIRegister(
    *, username: str, name: str, description: str
)
```

Command to register a project name on PyPI.

Methods:

- **`__call__`** –

  Run the command.

Attributes:

- **`description`** (`str`) –

  Description of the project on PyPI.
- **`name`** (`str`) –

  Name to register.
- **`username`** (`str`) –

  Username on PyPI (your account).

### description

```
description: str
```

Description of the project on PyPI.

### name

```
name: str
```

Name to register.

### username

```
username: str
```

Username on PyPI (your account).

### \_\_call\_\_

```
__call__() -> Any
```

Run the command.

## CommandSponsors

```
CommandSponsors(
    *,
    subcommand: CommandSponsorsList
    | CommandSponsorsShow
    | CommandSponsorsTeamList
    | CommandSponsorsTeamSync,
)
```

Command to manage sponsors.

Attributes:

- **`subcommand`** (`CommandSponsorsList | CommandSponsorsShow | CommandSponsorsTeamList | CommandSponsorsTeamSync`) –

  The selected subcommand.

### subcommand

```
subcommand: (
    CommandSponsorsList
    | CommandSponsorsShow
    | CommandSponsorsTeamList
    | CommandSponsorsTeamSync
)
```

The selected subcommand.

## CommandSponsorsList

```
CommandSponsorsList(
    *,
    github_sponsored_account: str = "",
    include_users: list[str] = list(),
    exclude_users: list[str] = list(),
    github_beneficiaries: dict[str, list[str]] = dict(),
    github_token: str = "",
    polar_sponsored_account: str = "",
    polar_beneficiaries: dict[str, list[str]] = dict(),
    polar_token: str = "",
    minimum_amount: int = 0,
    public: bool = False,
    sponsorships: bool = False,
    insiders: bool = False,
    voters: bool = False,
    sponsor: str = "",
)
```

Bases: `_CommandSponsorsQuery`

Command to list sponsors.

Methods:

- **`__call__`** –

  Run the command.

Attributes:

- **`exclude_users`** (`list[str]`) –

  Users who never get Insiders access.
- **`github_beneficiaries`** (`dict[str, list[str]]`) –

  Beneficiaries of GitHub sponsors.
- **`github_sponsored_account`** (`str`) –

  The sponsored account on GitHub Sponsors.
- **`github_token`** (`str`) –

  A GitHub token. Recommended scopes: `admin:org` and `read:user`.
- **`include_users`** (`list[str]`) –

  Users who always get Insiders access.
- **`insiders`** (`bool`) –

  Only list users with Insiders access.
- **`minimum_amount`** (`int`) –

  Minimum amount to be considered an insider.
- **`polar_beneficiaries`** (`dict[str, list[str]]`) –

  Beneficiaries of Polar sponsors.
- **`polar_sponsored_account`** (`str`) –

  The sponsored account on Polar.
- **`polar_token`** (`str`) –

  A Polar token. Recommended scopes: `user:read`, `issues:read`, `subscriptions:read`.
- **`public`** (`bool`) –

  Only use public sponsorships.
- **`sponsor`** (`str`) –

  Only list beneficiaries of ACCOUNT@PLATFORM (default platform: github).
- **`sponsorships`** (`bool`) –

  List sponsorships and all their beneficiaries.
- **`voters`** (`bool`) –

  Only list users with voting power.

### exclude\_users

```
exclude_users: list[str] = field(default_factory=list)
```

Users who never get Insiders access.

### github\_beneficiaries

```
github_beneficiaries: dict[str, list[str]] = field(
    default_factory=dict
)
```

Beneficiaries of GitHub sponsors.

### github\_sponsored\_account

```
github_sponsored_account: str = ''
```

The sponsored account on GitHub Sponsors.

### github\_token

```
github_token: str = ''
```

A GitHub token. Recommended scopes: `admin:org` and `read:user`.

### include\_users

```
include_users: list[str] = field(default_factory=list)
```

Users who always get Insiders access.

### insiders

```
insiders: bool = False
```

Only list users with Insiders access.

### minimum\_amount

```
minimum_amount: int = 0
```

Minimum amount to be considered an insider.

### polar\_beneficiaries

```
polar_beneficiaries: dict[str, list[str]] = field(
    default_factory=dict
)
```

Beneficiaries of Polar sponsors.

### polar\_sponsored\_account

```
polar_sponsored_account: str = ''
```

The sponsored account on Polar.

### polar\_token

```
polar_token: str = ''
```

A Polar token. Recommended scopes: `user:read`, `issues:read`, `subscriptions:read`.

### public

```
public: bool = False
```

Only use public sponsorships.

### sponsor

```
sponsor: str = ''
```

Only list beneficiaries of ACCOUNT@PLATFORM (default platform: github).

### sponsorships

```
sponsorships: bool = False
```

List sponsorships and all their beneficiaries.

### voters

```
voters: bool = False
```

Only list users with voting power.

### \_\_call\_\_

```
__call__() -> int
```

Run the command.

Returns:

- `int` –

  Return code.

## CommandSponsorsShow

```
CommandSponsorsShow(
    *,
    github_sponsored_account: str = "",
    include_users: list[str] = list(),
    exclude_users: list[str] = list(),
    github_beneficiaries: dict[str, list[str]] = dict(),
    github_token: str = "",
    polar_sponsored_account: str = "",
    polar_beneficiaries: dict[str, list[str]] = dict(),
    polar_token: str = "",
    minimum_amount: int = 0,
    public: bool = False,
    user: str,
)
```

Bases: `_CommandSponsorsQuery`

Command to show a user's benefits and linked sponsorships.

Methods:

- **`__call__`** –

  Run the command.

Attributes:

- **`exclude_users`** (`list[str]`) –

  Users who never get Insiders access.
- **`github_beneficiaries`** (`dict[str, list[str]]`) –

  Beneficiaries of GitHub sponsors.
- **`github_sponsored_account`** (`str`) –

  The sponsored account on GitHub Sponsors.
- **`github_token`** (`str`) –

  A GitHub token. Recommended scopes: `admin:org` and `read:user`.
- **`include_users`** (`list[str]`) –

  Users who always get Insiders access.
- **`minimum_amount`** (`int`) –

  Minimum amount to be considered an insider.
- **`polar_beneficiaries`** (`dict[str, list[str]]`) –

  Beneficiaries of Polar sponsors.
- **`polar_sponsored_account`** (`str`) –

  The sponsored account on Polar.
- **`polar_token`** (`str`) –

  A Polar token. Recommended scopes: `user:read`, `issues:read`, `subscriptions:read`.
- **`public`** (`bool`) –

  Only use public sponsorships.
- **`user`** (`str`) –

  GitHub username to query.

### exclude\_users

```
exclude_users: list[str] = field(default_factory=list)
```

Users who never get Insiders access.

### github\_beneficiaries

```
github_beneficiaries: dict[str, list[str]] = field(
    default_factory=dict
)
```

Beneficiaries of GitHub sponsors.

### github\_sponsored\_account

```
github_sponsored_account: str = ''
```

The sponsored account on GitHub Sponsors.

### github\_token

```
github_token: str = ''
```

A GitHub token. Recommended scopes: `admin:org` and `read:user`.

### include\_users

```
include_users: list[str] = field(default_factory=list)
```

Users who always get Insiders access.

### minimum\_amount

```
minimum_amount: int = 0
```

Minimum amount to be considered an insider.

### polar\_beneficiaries

```
polar_beneficiaries: dict[str, list[str]] = field(
    default_factory=dict
)
```

Beneficiaries of Polar sponsors.

### polar\_sponsored\_account

```
polar_sponsored_account: str = ''
```

The sponsored account on Polar.

### polar\_token

```
polar_token: str = ''
```

A Polar token. Recommended scopes: `user:read`, `issues:read`, `subscriptions:read`.

### public

```
public: bool = False
```

Only use public sponsorships.

### user

```
user: str
```

GitHub username to query.

### \_\_call\_\_

```
__call__() -> int
```

Run the command.

Returns:

- `int` –

  Return code.

## CommandSponsorsTeamList

```
CommandSponsorsTeamList()
```

Command to list team memberships.

Methods:

- **`__call__`** –

  Run the command.

### \_\_call\_\_

```
__call__() -> int
```

Run the command.

Returns:

- `int` –

  Return code.

## CommandSponsorsTeamSync

```
CommandSponsorsTeamSync(
    *,
    insiders_team: str,
    github_sponsored_account: str = "",
    include_users: list[str] = list(),
    exclude_users: list[str] = list(),
    github_beneficiaries: dict[str, list[str]] = dict(),
    github_token: str = "",
    polar_sponsored_account: str = "",
    polar_beneficiaries: dict[str, list[str]] = dict(),
    polar_token: str = "",
    minimum_amount: int = 0,
    dry_run: bool = False,
)
```

Command to sync team memberships with current sponsors.

Methods:

- **`__call__`** –

  Run the command.

Attributes:

- **`dry_run`** (`bool`) –

  Display the changes that would be made, without making them.
- **`exclude_users`** (`list[str]`) –

  Users that should never be in the team.
- **`github_beneficiaries`** (`dict[str, list[str]]`) –

  A mapping of users belonging to sponsoring organizations.
- **`github_sponsored_account`** (`str`) –

  The sponsored account on GitHub Sponsors.
- **`github_token`** (`str`) –

  A GitHub token. Recommended scopes: `admin:org` and `read:user`.
- **`include_users`** (`list[str]`) –

  Users that should always be in the team.
- **`insiders_team`** (`str`) –

  The GitHub team to sync.
- **`minimum_amount`** (`int`) –

  Minimum amount to be considered an insider.
- **`polar_beneficiaries`** (`dict[str, list[str]]`) –

  Beneficiaries of Polar sponsors.
- **`polar_sponsored_account`** (`str`) –

  The sponsored account on Polar.
- **`polar_token`** (`str`) –

  A Polar token. Recommended scopes: `user:read`, `issues:read`, `subscriptions:read`.

### dry\_run

```
dry_run: bool = False
```

Display the changes that would be made, without making them.

### exclude\_users

```
exclude_users: list[str] = field(default_factory=list)
```

Users that should never be in the team.

### github\_beneficiaries

```
github_beneficiaries: dict[str, list[str]] = field(
    default_factory=dict
)
```

A mapping of users belonging to sponsoring organizations.

### github\_sponsored\_account

```
github_sponsored_account: str = ''
```

The sponsored account on GitHub Sponsors.

### github\_token

```
github_token: str = ''
```

A GitHub token. Recommended scopes: `admin:org` and `read:user`.

### include\_users

```
include_users: list[str] = field(default_factory=list)
```

Users that should always be in the team.

### insiders\_team

```
insiders_team: str
```

The GitHub team to sync.

### minimum\_amount

```
minimum_amount: int = 0
```

Minimum amount to be considered an insider.

### polar\_beneficiaries

```
polar_beneficiaries: dict[str, list[str]] = field(
    default_factory=dict
)
```

Beneficiaries of Polar sponsors.

### polar\_sponsored\_account

```
polar_sponsored_account: str = ''
```

The sponsored account on Polar.

### polar\_token

```
polar_token: str = ''
```

A Polar token. Recommended scopes: `user:read`, `issues:read`, `subscriptions:read`.

### \_\_call\_\_

```
__call__() -> int
```

Run the command.

Returns:

- `int` –

  Return code.

## Config

```
Config(
    *,
    backlog_namespaces: list[str] | Unset = config_field(
        "backlog.namespaces"
    ),
    backlog_sort: list[Callable] | Unset = config_field(
        "backlog.sort", transform="_eval_sort"
    ),
    backlog_limit: int | Unset = config_field(
        "backlog.limit"
    ),
    backlog_issue_labels: dict[str, str]
    | Unset = config_field("backlog.issue-labels"),
    backlog_github_token_command: str
    | Unset = config_field("backlog.github-token-command"),
    backlog_polar_token_command: str | Unset = config_field(
        "backlog.polar-token-command"
    ),
    index_url: str | Unset = config_field("index.url"),
    index_username: str | Unset = config_field(
        "index.username"
    ),
    index_password: str | Unset = config_field(
        "index.password"
    ),
    index_start_in_background: bool | Unset = config_field(
        "index.start-in-background"
    ),
    index_distributions_directory: str
    | Unset = config_field("index.distributions-directory"),
    index_sources_directory: str | Unset = config_field(
        "index.sources-directory"
    ),
    index_log_path: str | Unset = config_field(
        "index.log-path"
    ),
    project_github_username: str | Unset = config_field(
        "project.github-username"
    ),
    project_namespace: str | Unset = config_field(
        "project.namespace"
    ),
    project_insiders_namespace: str | Unset = config_field(
        "project.insiders-namespace"
    ),
    project_directory: str | Unset = config_field(
        "project.directory"
    ),
    project_insiders_directory: str | Unset = config_field(
        "project.insiders-directory"
    ),
    project_register_on_pypi: bool | Unset = config_field(
        "project.register-on-pypi"
    ),
    project_pypi_username: str | Unset = config_field(
        "project.pypi-username"
    ),
    project_post_creation_command: str
    | list[str]
    | Unset = config_field("project.post-creation-command"),
    project_copier_template: str | Unset = config_field(
        "project.copier-template"
    ),
    project_copier_template_answers: dict[str, str]
    | Unset = config_field(
        "project.copier-template-answers"
    ),
    sponsors_minimum_amount: int | Unset = config_field(
        "sponsors.minimum-amount"
    ),
    sponsors_github_sponsored_account: str
    | Unset = config_field(
        "sponsors.github-sponsored-account"
    ),
    sponsors_github_token_command: str
    | Unset = config_field("sponsors.github-token-command"),
    sponsors_github_beneficiaries: dict[str, set[str]]
    | Unset = config_field("sponsors.github-beneficiaries"),
    sponsors_polar_sponsored_account: str
    | Unset = config_field(
        "sponsors.polar-sponsored-account"
    ),
    sponsors_polar_token_command: str
    | Unset = config_field("sponsors.polar-token-command"),
    sponsors_polar_beneficiaries: dict[str, set[str]]
    | Unset = config_field("sponsors.polar-beneficiaries"),
    sponsors_insiders_team: str | Unset = config_field(
        "sponsors.insiders-team"
    ),
    sponsors_include_users: set[str] | Unset = config_field(
        "sponsors.include-users"
    ),
    sponsors_exclude_users: set[str] | Unset = config_field(
        "sponsors.exclude-users"
    ),
)
```

Configuration for the insiders project.

Methods:

- **`from_default_location`** –

  Load configuration from the default location.
- **`from_file`** –

  Load configuration from a file.

Attributes:

- **`backlog_github_token`** (`str | Unset`) –

  Get the GitHub token for backlog operations.
- **`backlog_github_token_command`** (`str | Unset`) –

  Command to obtain a GitHub token for the backlog.
- **`backlog_issue_labels`** (`dict[str, str] | Unset`) –

  Map of label names to their display value (emojis, typically).
- **`backlog_limit`** (`int | Unset`) –

  Limit the number of displayed issues.
- **`backlog_namespaces`** (`list[str] | Unset`) –

  GitHub namespaces to fetch issues from.
- **`backlog_polar_token`** (`str | Unset`) –

  Get the Polar token for backlog operations.
- **`backlog_polar_token_command`** (`str | Unset`) –

  Command to obtain a Polar token for the backlog.
- **`backlog_sort`** (`list[Callable] | Unset`) –

  Sort strategies to apply to the backlog.
- **`index_distributions_directory`** (`str | Unset`) –

  Directory to store generated Python project distributions.
- **`index_log_path`** (`str | Unset`) –

  Where to write the index server logs to.
- **`index_password`** (`str | Unset`) –

  Password for index lookups and uploads.
- **`index_sources_directory`** (`str | Unset`) –

  Directory to store project sources (cloned repositories).
- **`index_start_in_background`** (`bool | Unset`) –

  Whether to start the index server in the background.
- **`index_url`** (`str | Unset`) –

  URL of the index server.
- **`index_username`** (`str | Unset`) –

  Username for index lookups and uploads.
- **`project_copier_template`** (`str | Unset`) –

  Copier template to generate new projects with.
- **`project_copier_template_answers`** (`dict[str, str] | Unset`) –

  Copier template answers to use when generating a project.
- **`project_directory`** (`str | Unset`) –

  Directory in which to clone created public projects.
- **`project_github_username`** (`str | Unset`) –

  GitHub username to use for operations.
- **`project_insiders_directory`** (`str | Unset`) –

  Directory in which to clone created private projects.
- **`project_insiders_namespace`** (`str | Unset`) –

  GitHub namespace to create insiders projects in.
- **`project_namespace`** (`str | Unset`) –

  GitHub namespace to create public projects in.
- **`project_post_creation_command`** (`str | list[str] | Unset`) –

  Command to run after creating a project.
- **`project_pypi_username`** (`str | Unset`) –

  PyPI username to use when registering projects on PyPI.
- **`project_register_on_pypi`** (`bool | Unset`) –

  Whether to register new projects on PyPI after creating them.
- **`sponsors_exclude_users`** (`set[str] | Unset`) –

  GitHub users to never include in the insiders team (even sponsors).
- **`sponsors_github_beneficiaries`** (`dict[str, set[str]] | Unset`) –

  Map of GitHub sponsors to their beneficiaries.
- **`sponsors_github_sponsored_account`** (`str | Unset`) –

  GitHub account receiving sponsorships.
- **`sponsors_github_token`** (`str | Unset`) –

  Get the GitHub token for sponsors operations.
- **`sponsors_github_token_command`** (`str | Unset`) –

  Command to obtain a GitHub token.
- **`sponsors_include_users`** (`set[str] | Unset`) –

  GitHub users to always include in the insiders team (even non-sponsors).
- **`sponsors_insiders_team`** (`str | Unset`) –

  GitHub team to add insiders to.
- **`sponsors_minimum_amount`** (`int | Unset`) –

  Minimum sponsorship amount to be considered an insider.
- **`sponsors_polar_beneficiaries`** (`dict[str, set[str]] | Unset`) –

  Map of Polar sponsors to their beneficiaries.
- **`sponsors_polar_sponsored_account`** (`str | Unset`) –

  Polar account receiving sponsorships.
- **`sponsors_polar_token`** (`str | Unset`) –

  Get the Polar token for sponsors operations.
- **`sponsors_polar_token_command`** (`str | Unset`) –

  Command to obtain a Polar token for the sponsors.

### backlog\_github\_token

```
backlog_github_token: str | Unset
```

Get the GitHub token for backlog operations.

### backlog\_github\_token\_command

```
backlog_github_token_command: str | Unset = config_field(
    "backlog.github-token-command"
)
```

Command to obtain a GitHub token for the backlog.

### backlog\_issue\_labels

```
backlog_issue_labels: dict[str, str] | Unset = config_field(
    "backlog.issue-labels"
)
```

Map of label names to their display value (emojis, typically).

### backlog\_limit

```
backlog_limit: int | Unset = config_field('backlog.limit')
```

Limit the number of displayed issues.

### backlog\_namespaces

```
backlog_namespaces: list[str] | Unset = config_field(
    "backlog.namespaces"
)
```

GitHub namespaces to fetch issues from.

### backlog\_polar\_token

```
backlog_polar_token: str | Unset
```

Get the Polar token for backlog operations.

### backlog\_polar\_token\_command

```
backlog_polar_token_command: str | Unset = config_field(
    "backlog.polar-token-command"
)
```

Command to obtain a Polar token for the backlog.

### backlog\_sort

```
backlog_sort: list[Callable] | Unset = config_field(
    "backlog.sort", transform="_eval_sort"
)
```

Sort strategies to apply to the backlog.

### index\_distributions\_directory

```
index_distributions_directory: str | Unset = config_field(
    "index.distributions-directory"
)
```

Directory to store generated Python project distributions.

### index\_log\_path

```
index_log_path: str | Unset = config_field("index.log-path")
```

Where to write the index server logs to.

### index\_password

```
index_password: str | Unset = config_field("index.password")
```

Password for index lookups and uploads.

### index\_sources\_directory

```
index_sources_directory: str | Unset = config_field(
    "index.sources-directory"
)
```

Directory to store project sources (cloned repositories).

### index\_start\_in\_background

```
index_start_in_background: bool | Unset = config_field(
    "index.start-in-background"
)
```

Whether to start the index server in the background.

### index\_url

```
index_url: str | Unset = config_field('index.url')
```

URL of the index server.

### index\_username

```
index_username: str | Unset = config_field("index.username")
```

Username for index lookups and uploads.

### project\_copier\_template

```
project_copier_template: str | Unset = config_field(
    "project.copier-template"
)
```

Copier template to generate new projects with.

### project\_copier\_template\_answers

```
project_copier_template_answers: dict[str, str] | Unset = (
    config_field("project.copier-template-answers")
)
```

Copier template answers to use when generating a project.

### project\_directory

```
project_directory: str | Unset = config_field(
    "project.directory"
)
```

Directory in which to clone created public projects.

### project\_github\_username

```
project_github_username: str | Unset = config_field(
    "project.github-username"
)
```

GitHub username to use for operations.

### project\_insiders\_directory

```
project_insiders_directory: str | Unset = config_field(
    "project.insiders-directory"
)
```

Directory in which to clone created private projects.

### project\_insiders\_namespace

```
project_insiders_namespace: str | Unset = config_field(
    "project.insiders-namespace"
)
```

GitHub namespace to create insiders projects in.

### project\_namespace

```
project_namespace: str | Unset = config_field(
    "project.namespace"
)
```

GitHub namespace to create public projects in.

### project\_post\_creation\_command

```
project_post_creation_command: str | list[str] | Unset = (
    config_field("project.post-creation-command")
)
```

Command to run after creating a project.

### project\_pypi\_username

```
project_pypi_username: str | Unset = config_field(
    "project.pypi-username"
)
```

PyPI username to use when registering projects on PyPI.

### project\_register\_on\_pypi

```
project_register_on_pypi: bool | Unset = config_field(
    "project.register-on-pypi"
)
```

Whether to register new projects on PyPI after creating them.

### sponsors\_exclude\_users

```
sponsors_exclude_users: set[str] | Unset = config_field(
    "sponsors.exclude-users"
)
```

GitHub users to never include in the insiders team (even sponsors).

### sponsors\_github\_beneficiaries

```
sponsors_github_beneficiaries: (
    dict[str, set[str]] | Unset
) = config_field("sponsors.github-beneficiaries")
```

Map of GitHub sponsors to their beneficiaries.

### sponsors\_github\_sponsored\_account

```
sponsors_github_sponsored_account: str | Unset = (
    config_field("sponsors.github-sponsored-account")
)
```

GitHub account receiving sponsorships.

### sponsors\_github\_token

```
sponsors_github_token: str | Unset
```

Get the GitHub token for sponsors operations.

### sponsors\_github\_token\_command

```
sponsors_github_token_command: str | Unset = config_field(
    "sponsors.github-token-command"
)
```

Command to obtain a GitHub token.

### sponsors\_include\_users

```
sponsors_include_users: set[str] | Unset = config_field(
    "sponsors.include-users"
)
```

GitHub users to always include in the insiders team (even non-sponsors).

### sponsors\_insiders\_team

```
sponsors_insiders_team: str | Unset = config_field(
    "sponsors.insiders-team"
)
```

GitHub team to add insiders to.

### sponsors\_minimum\_amount

```
sponsors_minimum_amount: int | Unset = config_field(
    "sponsors.minimum-amount"
)
```

Minimum sponsorship amount to be considered an insider.

### sponsors\_polar\_beneficiaries

```
sponsors_polar_beneficiaries: (
    dict[str, set[str]] | Unset
) = config_field("sponsors.polar-beneficiaries")
```

Map of Polar sponsors to their beneficiaries.

### sponsors\_polar\_sponsored\_account

```
sponsors_polar_sponsored_account: str | Unset = (
    config_field("sponsors.polar-sponsored-account")
)
```

Polar account receiving sponsorships.

### sponsors\_polar\_token

```
sponsors_polar_token: str | Unset
```

Get the Polar token for sponsors operations.

### sponsors\_polar\_token\_command

```
sponsors_polar_token_command: str | Unset = config_field(
    "sponsors.polar-token-command"
)
```

Command to obtain a Polar token for the sponsors.

### from\_default\_location

```
from_default_location() -> Config
```

Load configuration from the default location.

### from\_file

```
from_file(path: str | Path) -> Config
```

Load configuration from a file.

## GitHub

```
GitHub(token: str)
```

Bases: `_Client`

GitHub client.

Parameters:

- ### **`token`**

  (`str`) –

  A GitHub token. Recommended scopes: `admin:org` and `read:user`.

Methods:

- **`consolidate_beneficiaries`** –

  Consolidate beneficiaries from sponsors data.
- **`create_repo`** –

  Create a repository.
- **`get_failed_invites`** –
- **`get_issues`** –

  Get issues and pull requests from GitHub.
- **`get_org_members`** –

  Get organization members (username only).
- **`get_sponsors`** –

  Get GitHub sponsors.
- **`get_team_invites`** –

  Get pending invitations to a GitHub team.
- **`get_team_members`** –

  Get members of a GitHub team.
- **`grant_access`** –

  Grant access to a user to a GitHub team.
- **`is_org`** –

  Check if an account is an organization.
- **`revoke_access`** –

  Revoke access from a user to a GitHub team.
- **`sync_team`** –

  Sync sponsors with members of a GitHub team.

Attributes:

- **`http_client`** (`Client`) –

  HTTP client.
- **`name`** (`str`) –

  The name of the client.

### http\_client

```
http_client: Client = httpx.Client(
    base_url="https://api.github.com",
    headers={"Authorization": f"Bearer {token}"}
    if token
    else {},
)
```

HTTP client.

### name

```
name: str = 'GitHub'
```

The name of the client.

### consolidate\_beneficiaries

```
consolidate_beneficiaries(
    sponsors: Sponsors,
    beneficiaries: Mapping[
        str,
        Mapping[
            str, Iterable[str | Mapping[str, str | bool]]
        ],
    ],
) -> None
```

Consolidate beneficiaries from sponsors data.

Parameters:

- #### **`sponsors`**

  (`Sponsors`) –

  Sponsors data.
- #### **`beneficiaries`**

  (`Mapping[str, Mapping[str, Iterable[str | Mapping[str, str | bool]]]]`) –

  Beneficiaries data. It's a mapping of platform to account name to a list of beneficiaries.

### create\_repo

```
create_repo(
    repository: str,
    *,
    description: str | None = None,
    homepage: str | None = None,
    private: bool = False,
    has_issues: bool = False,
    has_projects: bool = False,
    has_wiki: bool = False,
    has_discussions: bool = False,
) -> None
```

Create a repository.

Parameters:

- #### **`repository`**

  (`str`) –

  The repository, like `namespace/repo`.
- #### **`description`**

  (`str | None`, default: `None` ) –

  The repository description.
- #### **`homepage`**

  (`str | None`, default: `None` ) –

  The repository homepage.
- #### **`private`**

  (`bool`, default: `False` ) –

  Whether the repository is private.
- #### **`has_issues`**

  (`bool`, default: `False` ) –

  Enable issues.
- #### **`has_projects`**

  (`bool`, default: `False` ) –

  Enable projects.
- #### **`has_wiki`**

  (`bool`, default: `False` ) –

  Enable the wiki.
- #### **`has_discussions`**

  (`bool`, default: `False` ) –

  Enable discussions.

### get\_failed\_invites

```
get_failed_invites(org: str) -> set[str]
```

Parameters:

- #### **`org`**

  (`str`) –

  The organization name.

Returns:

- `set[str]` –

  A set of member names.

### get\_issues

```
get_issues(
    github_accounts: Iterable[str],
    known_github_users: Iterable[Account] | None = None,
    *,
    allow_labels: set[str] | None = None,
) -> dict[tuple[str, str], Issue]
```

Get issues and pull requests from GitHub.

Parameters:

- #### **`github_accounts`**

  (`Iterable[str]`) –

  A list of GitHub account names.
- #### **`known_github_users`**

  (`Iterable[Account] | None`, default: `None` ) –

  Known user accounts.
- #### **`allow_labels`**

  (`set[str] | None`, default: `None` ) –

  A set of labels to keep.

Returns:

- `dict[tuple[str, str], Issue]` –

  A dictionary of issues and pull requests.

### get\_org\_members

```
get_org_members(org: str) -> set[str]
```

Get organization members (username only).

Parameters:

- #### **`org`**

  (`str`) –

  The organization name.

Returns:

- `set[str]` –

  A set of member names.

### get\_sponsors

```
get_sponsors(*, exclude_private: bool = False) -> Sponsors
```

Get GitHub sponsors.

Returns:

- `Sponsors` –

  Sponsors data.

### get\_team\_invites

```
get_team_invites(org: str, team: str) -> set[str]
```

Get pending invitations to a GitHub team.

Parameters:

- #### **`org`**

  (`str`) –

  The organization name.
- #### **`team`**

  (`str`) –

  The team name.

Returns:

- `set[str]` –

  A set of member names.

### get\_team\_members

```
get_team_members(org: str, team: str) -> set[str]
```

Get members of a GitHub team.

Parameters:

- #### **`org`**

  (`str`) –

  The organization name.
- #### **`team`**

  (`str`) –

  The team name.

Returns:

- `set[str]` –

  A set of member names.

### grant\_access

```
grant_access(user: str, org: str, team: str) -> None
```

Grant access to a user to a GitHub team.

Parameters:

- #### **`user`**

  (`str`) –

  A username.
- #### **`org`**

  (`str`) –

  An organization name.
- #### **`team`**

  (`str`) –

  A team name.

### is\_org

```
is_org(account: str) -> bool
```

Check if an account is an organization.

Parameters:

- #### **`account`**

  (`str`) –

  An account name.

Returns:

- `bool` –

  Whether the account is an organization.

### revoke\_access

```
revoke_access(user: str, org: str, team: str) -> None
```

Revoke access from a user to a GitHub team.

Parameters:

- #### **`user`**

  (`str`) –

  A username.
- #### **`org`**

  (`str`) –

  An organization name.
- #### **`team`**

  (`str`) –

  A team name.

### sync\_team

```
sync_team(
    team: str,
    *,
    sponsors: Sponsors | None = None,
    min_amount: int | None = None,
    include_users: set[str] | None = None,
    exclude_users: set[str] | None = None,
    dry_run: bool = False,
) -> None
```

Sync sponsors with members of a GitHub team.

Parameters:

- #### **`team`**

  (`str`) –

  GitHub team to sync sponsors with.
- #### **`sponsors`**

  (`Sponsors | None`, default: `None` ) –

  Sponsors data.
- #### **`min_amount`**

  (`int | None`, default: `None` ) –

  Minimum amount to be considered a sponsor.
- #### **`include_users`**

  (`set[str] | None`, default: `None` ) –

  Users to always grant access to.
- #### **`exclude_users`**

  (`set[str] | None`, default: `None` ) –

  Users to never grant access to.
- #### **`dry_run`**

  (`bool`, default: `False` ) –

  Display changes without applying them.

## Index

```
Index(
    url: str = DEFAULT_INDEX_URL,
    git_dir: Path = DEFAULT_REPO_DIR,
    dist_dir: Path = DEFAULT_DIST_DIR,
    username: str = DEFAULT_INDEX_USERNAME,
    password: str = DEFAULT_INDEX_PASSWORD,
)
```

Index of repositories.

Parameters:

- ### **`url`**

  (`str`, default: `DEFAULT_INDEX_URL` ) –

  The URL of the package index.
- ### **`git_dir`**

  (`Path`, default: `DEFAULT_REPO_DIR` ) –

  The directory in which to clone the repositories.
- ### **`dist_dir`**

  (`Path`, default: `DEFAULT_DIST_DIR` ) –

  The directory in which to store the distributions.
- ### **`username`**

  (`str`, default: `DEFAULT_INDEX_USERNAME` ) –

  The username for index lookups and uploads.
- ### **`password`**

  (`str`, default: `DEFAULT_INDEX_PASSWORD` ) –

  The password for index lookups and uploads.

Methods:

- **`add`** –

  Add a repository to the index.
- **`exists`** –

  Tell if a package version exists.
- **`latest`** –

  Get the latest version of a package.
- **`list_distributions`** –

  List the distributions in the index.
- **`list_projects`** –

  List the projects in the index.
- **`logs`** –

  Return the logs file path.
- **`remove`** –

  Remove a repository from the index.
- **`start`** –

  Start the server.
- **`status`** –

  Return the server status as a dict of metadata.
- **`stop`** –

  Stop the server.
- **`update`** –

  Update PyPI packages.
- **`upload`** –

  Upload distributions.

Attributes:

- **`dist_dir`** (`Path`) –

  The directory in which to store the distributions.
- **`git_dir`** (`Path`) –

  The directory in which to clone the repositories.
- **`password`** (`str`) –

  The password for index lookups and uploads.
- **`port`** (`int`) –

  The port of the index server.
- **`url`** (`str`) –

  The URL of the index.
- **`username`** (`str`) –

  The username for index lookups and uploads.

### dist\_dir

```
dist_dir: Path = dist_dir
```

The directory in which to store the distributions.

### git\_dir

```
git_dir: Path = git_dir
```

The directory in which to clone the repositories.

### password

```
password: str = password
```

The password for index lookups and uploads.

### port

```
port: int = parsed.port or 80
```

The port of the index server.

### url

```
url: str = url
```

The URL of the index.

### username

```
username: str = username
```

The username for index lookups and uploads.

### add

```
add(git_url: str, repo: str | None = None) -> None
```

Add a repository to the index.

### exists

```
exists(name: str, version: str) -> bool
```

Tell if a package version exists.

Parameters:

- #### **`name`**

  (`str`) –

  The package name (distribution name).
- #### **`version`**

  (`str`) –

  The package version.

Returns:

- `bool` –

  Whether the package version exists or not.

### latest

```
latest(name: str) -> str | None
```

Get the latest version of a package.

Parameters:

- #### **`name`**

  (`str`) –

  The package name (distribution name).

Returns:

- `str | None` –

  The version as a string, or none.

### list\_distributions

```
list_distributions() -> Iterator[Path]
```

List the distributions in the index.

### list\_projects

```
list_projects() -> Iterator[Path]
```

List the projects in the index.

### logs

```
logs() -> str
```

Return the logs file path.

### remove

```
remove(repo: str) -> None
```

Remove a repository from the index.

### start

```
start(
    *, background: bool = False, log_path: str | None = None
) -> None
```

Start the server.

### status

```
status() -> dict | None
```

Return the server status as a dict of metadata.

Returns:

- `dict | None` –

  Some metadata about the server process.

### stop

```
stop() -> bool
```

Stop the server.

Returns:

- `bool` –

  Whether the server was stopped or not.

### update

```
update(projects: Iterable[str] | None = None) -> None
```

Update PyPI packages.

For each configured repository, pull latest contents, checkout latest tag, and if the corresponding version is not present on the index, build and upload distributions.

### upload

```
upload(dists: Iterable[str | Path]) -> None
```

Upload distributions.

Parameters:

- #### **`dists`**

  (`Iterable[str | Path]`) –

  The distributions to upload.

## Issue

```
Issue(
    *,
    repository: str,
    number: int,
    title: str,
    created: datetime,
    author: Account,
    upvotes: set[Account] = set(),
    labels: set[str] = set(),
    is_pr: bool = False,
)
```

An issue or pull request.

Attributes:

- **`author`** (`Account`) –

  The issue/PR author.
- **`created`** (`datetime`) –

  The issue/PR creation date.
- **`funding`** (`int`) –

  Total funding for the issue.
- **`interested_users`** (`set[Account]`) –

  Author and upvoters.
- **`is_pr`** (`bool`) –

  Whether this is a pull request.
- **`labels`** (`set[str]`) –

  The issue/PR labels.
- **`number`** (`int`) –

  The issue/PR number.
- **`repository`** (`str`) –

  The issue/PR repository.
- **`sponsorships`** (`set[Sponsorship]`) –

  Sponsorships associated with the issue.
- **`title`** (`str`) –

  The issue/PR title.
- **`upvotes`** (`set[Account]`) –

  The issue/PR upvotes / upvoters.

### author

```
author: Account
```

The issue/PR author.

### created

```
created: datetime
```

The issue/PR creation date.

### funding

```
funding: int
```

Total funding for the issue.

### interested\_users

```
interested_users: set[Account]
```

Author and upvoters.

### is\_pr

```
is_pr: bool = False
```

Whether this is a pull request.

### labels

```
labels: set[str] = field(default_factory=set)
```

The issue/PR labels.

### number

```
number: int
```

The issue/PR number.

### repository

```
repository: str
```

The issue/PR repository.

### sponsorships

```
sponsorships: set[Sponsorship]
```

Sponsorships associated with the issue.

### title

```
title: str
```

The issue/PR title.

### upvotes

```
upvotes: set[Account] = field(default_factory=set)
```

The issue/PR upvotes / upvoters.

## Polar

```
Polar(token: str)
```

Bases: `_Client`

Polar client.

Parameters:

- ### **`token`**

  (`str`) –

  A Polar API token. Recommended scopes: `user:read`, `issues:read`, `subscriptions:read`.

Methods:

- **`get_sponsors`** –

  Get Polar sponsorships.

Attributes:

- **`http_client`** (`Client`) –

  HTTP client.
- **`name`** (`str`) –

  Client name.

### http\_client

```
http_client: Client = httpx.Client(
    base_url="https://api.polar.sh",
    headers={
        "Accept": "application/json",
        "Authorization": f"Bearer {token}",
    },
)
```

HTTP client.

### name

```
name: str = 'Polar'
```

Client name.

### get\_sponsors

```
get_sponsors(*, exclude_private: bool = False) -> Sponsors
```

Get Polar sponsorships.

Returns:

- `Sponsors` –

  Sponsors data.

## Sponsors

```
Sponsors(*, sponsorships: list[Sponsorship] = list())
```

Wrapper class for sponsorships.

Methods:

- **`__add__`** –

  Combine two Sponsors instances into a new one.
- **`__iadd__`** –

  Merge a second Sponsors instance into the current one.
- **`merge`** –

  Merge a second Sponsors instance into the current one.

Attributes:

- **`accounts`** (`set[Account]`) –

  Set of accounts who created sponsorships.
- **`beneficiaries`** (`dict[str, Beneficiary]`) –

  Beneficiaries of all sponsorships.
- **`sponsorships`** (`list[Sponsorship]`) –

  Sponsorships.

### accounts

```
accounts: set[Account]
```

Set of accounts who created sponsorships.

### beneficiaries

```
beneficiaries: dict[str, Beneficiary]
```

Beneficiaries of all sponsorships.

### sponsorships

```
sponsorships: list[Sponsorship] = field(
    default_factory=list
)
```

Sponsorships.

### \_\_add\_\_

```
__add__(other: Sponsors) -> Sponsors
```

Combine two Sponsors instances into a new one.

### \_\_iadd\_\_

```
__iadd__(other: Sponsors) -> Self
```

Merge a second Sponsors instance into the current one.

### merge

```
merge(other: Sponsors) -> Self
```

Merge a second Sponsors instance into the current one.

## Sponsorship

```
Sponsorship(
    *,
    private: bool = True,
    created: datetime,
    amount: int,
    account: Account,
    beneficiaries: dict[str, Beneficiary] = dict(),
)
```

A sponsorship.

Attributes:

- **`account`** (`Account`) –

  The account who created the sponsorship
- **`amount`** (`int`) –

  The amount of the sponsorship
- **`beneficiaries`** (`dict[str, Beneficiary]`) –

  Beneficiaries of this sponsorship.
- **`created`** (`datetime`) –

  The creation date of the sponsorship
- **`private`** (`bool`) –

  Indicates if the sponsorship is private

### account

```
account: Account
```

The account who created the sponsorship

### amount

```
amount: int
```

The amount of the sponsorship

### beneficiaries

```
beneficiaries: dict[str, Beneficiary] = field(
    default_factory=dict
)
```

Beneficiaries of this sponsorship.

### created

```
created: datetime
```

The creation date of the sponsorship

### private

```
private: bool = True
```

Indicates if the sponsorship is private

## Unset

```
Unset(key: str, transform: str | None = None)
```

A sentinel value for unset configuration options.

Attributes:

- **`key`** (`str`) –

  TOML key.
- **`name`** (`str`) –

  Config variable name.
- **`transform`** (`str | None`) –

  Name of the method to call to transform the config value.

### key

```
key: str = key
```

TOML key.

### name

```
name: str = key.replace('-', '_').replace('.', '_')
```

Config variable name.

### transform

```
transform: str | None = transform
```

Name of the method to call to transform the config value.

## config\_field

```
config_field(
    key: str, transform: str | None = None
) -> Unset
```

Get a dataclass field with a TOML key.

## get\_backlog

```
get_backlog(
    github_namespaces: list[str],
    github: GitHub,
    sponsors: Sponsors | None = None,
    issue_labels: set[str] | None = None,
) -> Backlog
```

Get the backlog.

## main

```
main(args: list[str] | None = None) -> int
```

Run the main program.

This function is executed when you type `insiders` or `python -m insiders`.

Parameters:

- ### **`args`**

  (`list[str] | None`, default: `None` ) –

  Arguments passed from the command line.

Returns:

- `int` –

  An exit code.

## new\_public\_and\_insiders\_github\_projects

```
new_public_and_insiders_github_projects(
    *,
    public_namespace: str,
    public_name: str,
    description: str,
    public_repo_path: str | Path,
    insiders_namespace: str | None = None,
    insiders_name: str | None = None,
    insiders_repo_path: str | Path,
    github_username: str | None = None,
    copier_template: str | None = None,
    copier_template_answers: dict[str, Any] | None = None,
    post_creation_command: str | list[str] | None = None,
) -> None
```

Create a new Insiders project on GitHub (public and private repositories).

Parameters:

- ### **`public_namespace`**

  (`str`) –

  Namespace of the public repository.
- ### **`public_name`**

  (`str`) –

  Name of the public repository.
- ### **`description`**

  (`str`) –

  Shared description.
- ### **`public_repo_path`**

  (`str | Path`) –

  Local path in which to clone the public repository.
- ### **`insiders_namespace`**

  (`str | None`, default: `None` ) –

  Namespace of the insiders repository. Defaults to the public namespace.
- ### **`insiders_name`**

  (`str | None`, default: `None` ) –

  Name of the insiders repository. Defaults to the public name.
- ### **`insiders_repo_path`**

  (`str | Path`) –

  Local path in which to clone the insiders repository.
- ### **`github_username`**

  (`str | None`, default: `None` ) –

  Username. Defaults to the public namespace value.
- ### **`copier_template`**

  (`str | None`, default: `None` ) –

  Copier template to initialize the local insiders repository with.
- ### **`copier_template_answers`**

  (`dict[str, Any] | None`, default: `None` ) –

  Answers to the Copier template questions.
- ### **`post_creation_command`**

  (`str | list[str] | None`, default: `None` ) –

  Command to run after creating the public repository.

## print\_backlog

```
print_backlog(
    backlog: Backlog,
    labels: dict[str, str] | None = None,
    limit: int = 0,
) -> None
```

Print the backlog.

Parameters:

- ### **`backlog`**

  (`Backlog`) –

  The backlog to print.
- ### **`labels`**

  (`dict[str, str] | None`, default: `None` ) –

  A map of label representations.
- ### **`limit`**

  (`int`, default: `0` ) –

  The maximum number of issues to print.

## print\_sponsors

```
print_sponsors(
    sponsors: Sponsors,
    min_amount: int,
    limit: int = 0,
    *,
    sponsorships: bool = False,
    insiders: bool = False,
    voters: bool = False,
    sponsor: str = "",
    user: str = "",
    include_users: set[str] | None = None,
    exclude_users: set[str] | None = None,
) -> None
```

Print users' benefits or sponsorships and their beneficiaries.

Filters are combined. Sponsorship filters select users without changing their total voting power or access from other sponsorships. In sponsorship view, show all beneficiaries of sponsorships linked to the selected users.

Parameters:

- ### **`sponsors`**

  (`Sponsors`) –

  The sponsors to print.
- ### **`min_amount`**

  (`int`) –

  The minimum total sponsorship amount for Insiders access.
- ### **`limit`**

  (`int`, default: `0` ) –

  The maximum number of users or sponsorships to print.
- ### **`sponsorships`**

  (`bool`, default: `False` ) –

  Whether to print sponsorships and all their beneficiaries.
- ### **`insiders`**

  (`bool`, default: `False` ) –

  Only show users with Insiders access.
- ### **`voters`**

  (`bool`, default: `False` ) –

  Only show users with positive voting power.
- ### **`sponsor`**

  (`str`, default: `''` ) –

  Filter by sponsoring ACCOUNT@PLATFORM, defaulting to GitHub.
- ### **`user`**

  (`str`, default: `''` ) –

  Filter by GitHub username.
- ### **`include_users`**

  (`set[str] | None`, default: `None` ) –

  Users who always get Insiders access.
- ### **`exclude_users`**

  (`set[str] | None`, default: `None` ) –

  Users who never get Insiders access.

## reserve\_pypi

```
reserve_pypi(
    username: str, name: str, description: str
) -> None
```

Reserve a name on PyPI.

Parameters:

- ### **`username`**

  (`str`) –

  Username on PyPI.
- ### **`name`**

  (`str`) –

  Name to reserve.
- ### **`description`**

  (`str`) –

  Description of the project on PyPI.

## update\_numbers\_file

```
update_numbers_file(
    sponsorships: list[Sponsorship],
    filepath: Path = Path("numbers.json"),
) -> None
```

Update the file storing sponsorship numbers.

Parameters:

- ### **`sponsorships`**

  (`list[Sponsorship]`) –

  List of sponsorships.
- ### **`filepath`**

  (`Path`, default: `Path('numbers.json')` ) –

  File-path to update.

## update\_sponsors\_file

```
update_sponsors_file(
    sponsorships: list[Sponsorship],
    filepath: Path = Path("sponsors.json"),
    *,
    exclude_private: bool = True,
) -> None
```

Update the file storing sponsors info.

Parameters:

- ### **`sponsorships`**

  (`list[Sponsorship]`) –

  List of sponsorships.
- ### **`filepath`**

  (`Path`, default: `Path('sponsors.json')` ) –

  File-path to update.
- ### **`exclude_private`**

  (`bool`, default: `True` ) –

  Whether to exclude private members.
