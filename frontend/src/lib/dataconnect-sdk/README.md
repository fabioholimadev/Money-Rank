# Generated TypeScript README
This README will guide you through the process of using the generated JavaScript SDK package for the connector `money-rank-connector`. It will also provide examples on how to use your generated SDK to call your Data Connect queries and mutations.

***NOTE:** This README is generated alongside the generated SDK. If you make changes to this file, they will be overwritten when the SDK is regenerated.*

# Table of Contents
- [**Overview**](#generated-javascript-readme)
- [**Accessing the connector**](#accessing-the-connector)
  - [*Connecting to the local Emulator*](#connecting-to-the-local-emulator)
- [**Queries**](#queries)
  - [*GetMyProfile*](#getmyprofile)
  - [*GetEditorialSeedState*](#geteditorialseedstate)
  - [*ListEditorialStudioData*](#listeditorialstudiodata)
  - [*GetLearningModuleVersionForEditorial*](#getlearningmoduleversionforeditorial)
  - [*GetActivityDefinitionVersionForEditorial*](#getactivitydefinitionversionforeditorial)
  - [*GetPublishedLearningModuleForStudent*](#getpublishedlearningmoduleforstudent)
  - [*GetPublishedActivityDefinitionForSession*](#getpublishedactivitydefinitionforsession)
  - [*ListMyProgress*](#listmyprogress)
  - [*ListMyCapiCoinTransactions*](#listmycapicointransactions)
  - [*GetMyCapiCoinTransactionBySource*](#getmycapicointransactionbysource)
  - [*GetMyActivityAttempt*](#getmyactivityattempt)
  - [*GetAuthoritativeActivitySession*](#getauthoritativeactivitysession)
  - [*GetAuthoritativeActivityResult*](#getauthoritativeactivityresult)
  - [*ListMyActivityAttempts*](#listmyactivityattempts)
  - [*GetEconomyConfig*](#geteconomyconfig)
  - [*ListVisibleCompetitionPeriods*](#listvisiblecompetitionperiods)
  - [*GetCompetitionRankings*](#getcompetitionrankings)
  - [*GetGlobalRankings*](#getglobalrankings)
  - [*GetCompetitionAbuseSignals*](#getcompetitionabusesignals)
  - [*ListTeacherCompetitionPeriods*](#listteachercompetitionperiods)
  - [*GetTeacherDashboard*](#getteacherdashboard)
  - [*GetPedagogicalBankStatus*](#getpedagogicalbankstatus)
  - [*ListActivePedagogicalItemsForActivity*](#listactivepedagogicalitemsforactivity)
  - [*ListStudentSeenPedagogicalItemIds*](#liststudentseenpedagogicalitemids)
  - [*GetPilotClassBinding*](#getpilotclassbinding)
  - [*ResolveCompetitionPeriodByKey*](#resolvecompetitionperiodbykey)
  - [*GetActiveTestRunForUser*](#getactivetestrunforuser)
  - [*GetTeacherTestRun*](#getteachertestrun)
  - [*GetPilotExportRows*](#getpilotexportrows)
  - [*GetLoadTestCleanupStatus*](#getloadtestcleanupstatus)
  - [*AuditFreshStartState*](#auditfreshstartstate)
  - [*GetMyWorkshopContext*](#getmyworkshopcontext)
  - [*ResolveWorkshopTeamByJoinCode*](#resolveworkshopteambyjoincode)
  - [*ListWorkshopEventsForTeacher*](#listworkshopeventsforteacher)
  - [*ListWorkshopTeamsForTeacher*](#listworkshopteamsforteacher)
  - [*GetWorkshopRankings*](#getworkshoprankings)
  - [*GetWorkshopTeacherDashboard*](#getworkshopteacherdashboard)
  - [*GetUserAccess*](#getuseraccess)
  - [*GetAdminOverview*](#getadminoverview)
  - [*GetStaffInviteStatus*](#getstaffinvitestatus)
- [**Mutations**](#mutations)
  - [*UpsertMyProfileWithAvatar*](#upsertmyprofilewithavatar)
  - [*CreateLearningModuleVersionEditorial*](#createlearningmoduleversioneditorial)
  - [*CreateActivityDefinitionVersionEditorial*](#createactivitydefinitionversioneditorial)
  - [*UpsertLearningModuleSeed*](#upsertlearningmoduleseed)
  - [*UpsertActivityDefinitionSeed*](#upsertactivitydefinitionseed)
  - [*UpdateLearningModuleDraftEditorial*](#updatelearningmoduledrafteditorial)
  - [*UpdateActivityDefinitionDraftEditorial*](#updateactivitydefinitiondrafteditorial)
  - [*SubmitLearningModuleForReviewEditorial*](#submitlearningmoduleforrevieweditorial)
  - [*SubmitActivityDefinitionForReviewEditorial*](#submitactivitydefinitionforrevieweditorial)
  - [*PublishLearningModuleVersionEditorial*](#publishlearningmoduleversioneditorial)
  - [*PublishActivityDefinitionVersionEditorial*](#publishactivitydefinitionversioneditorial)
  - [*CreateResearchReviewEditorial*](#createresearchrevieweditorial)
  - [*ReviewResearchEditorial*](#reviewresearcheditorial)
  - [*CreateContentAssetEditorial*](#createcontentasseteditorial)
  - [*UpsertMyProfileWithPhoto*](#upsertmyprofilewithphoto)
  - [*UpsertMyProfileWithoutSyncedPhoto*](#upsertmyprofilewithoutsyncedphoto)
  - [*SetUserRoleByEmail*](#setuserrolebyemail)
  - [*UpsertStudentProgress*](#upsertstudentprogress)
  - [*ApplyCapiCoinTransaction*](#applycapicointransaction)
  - [*UpsertEconomyConfig*](#upserteconomyconfig)
  - [*CreateCompetitionPeriod*](#createcompetitionperiod)
  - [*UpdateCompetitionPeriodStatus*](#updatecompetitionperiodstatus)
  - [*CreateTeacherCompetitionPeriod*](#createteachercompetitionperiod)
  - [*UpdateTeacherCompetitionPeriod*](#updateteachercompetitionperiod)
  - [*SetTeacherCompetitionPeriodStatus*](#setteachercompetitionperiodstatus)
  - [*DeleteTeacherCompetitionPeriod*](#deleteteachercompetitionperiod)
  - [*CreateAuthoritativeActivitySession*](#createauthoritativeactivitysession)
  - [*MarkAuthoritativeActivitySessionSubmitted*](#markauthoritativeactivitysessionsubmitted)
  - [*InitializeMyTrail*](#initializemytrail)
  - [*CompleteMyIntroduction*](#completemyintroduction)
  - [*CompleteMyCurrentPhaseContent*](#completemycurrentphasecontent)
  - [*RegisterMyCurrentPhaseAttempt*](#registermycurrentphaseattempt)
  - [*CompleteMyCurrentPhase*](#completemycurrentphase)
  - [*ExpireTestRuns*](#expiretestruns)
  - [*ActivateTeacherTestRun*](#activateteachertestrun)
  - [*EndTeacherTestRun*](#endteachertestrun)
  - [*CleanTeacherTestRun*](#cleanteachertestrun)
  - [*CreateTestActivitySession*](#createtestactivitysession)
  - [*RecordTestActivityAttempt*](#recordtestactivityattempt)
  - [*UpdateAuthoritativeActivitySessionState*](#updateauthoritativeactivitysessionstate)
  - [*ImportPedagogicalBank*](#importpedagogicalbank)
  - [*BindPilotClass*](#bindpilotclass)
  - [*UpsertPilotCompetitionPeriod*](#upsertpilotcompetitionperiod)
  - [*SeedLoadTestStudents*](#seedloadteststudents)
  - [*RecordLoadTestMetrics*](#recordloadtestmetrics)
  - [*CleanupMarkedLoadTestStudents*](#cleanupmarkedloadteststudents)
  - [*FinalizeLoadTestCleanup*](#finalizeloadtestcleanup)
  - [*ResetApplicationForFreshStart*](#resetapplicationforfreshstart)
  - [*CreateWorkshopEvent*](#createworkshopevent)
  - [*CreateWorkshopTeam*](#createworkshopteam)
  - [*DeleteEmptyWorkshopTeam*](#deleteemptyworkshopteam)
  - [*JoinWorkshopTeamAndCompleteProfile*](#joinworkshopteamandcompleteprofile)
  - [*RecordWorkshopActivityAttempt*](#recordworkshopactivityattempt)
  - [*CreateWorkshopCompetitionPeriod*](#createworkshopcompetitionperiod)
  - [*SetUserAdminFlag*](#setuseradminflag)
  - [*AcceptPendingStaffInvite*](#acceptpendingstaffinvite)
  - [*AdminCreateSchool*](#admincreateschool)
  - [*AdminUpdateSchool*](#adminupdateschool)
  - [*AdminAssignTeacher*](#adminassignteacher)
  - [*AdminRevokeTeacher*](#adminrevoketeacher)
  - [*AdminDeleteStaffInvite*](#admindeletestaffinvite)
  - [*AdminSetUserSchool*](#adminsetuserschool)
  - [*AssignStudentSchoolFromWorkshop*](#assignstudentschoolfromworkshop)

# Accessing the connector
A connector is a collection of Queries and Mutations. One SDK is generated for each connector - this SDK is generated for the connector `money-rank-connector`. You can find more information about connectors in the [Data Connect documentation](https://firebase.google.com/docs/data-connect#how-does).

You can use this generated SDK by importing from the package `@money-rank/dataconnect` as shown below. Both CommonJS and ESM imports are supported.

You can also follow the instructions from the [Data Connect documentation](https://firebase.google.com/docs/data-connect/web-sdk#set-client).

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig } from '@money-rank/dataconnect';

const dataConnect = getDataConnect(connectorConfig);
```

## Connecting to the local Emulator
By default, the connector will connect to the production service.

To connect to the emulator, you can use the following code.
You can also follow the emulator instructions from the [Data Connect documentation](https://firebase.google.com/docs/data-connect/web-sdk#instrument-clients).

```typescript
import { connectDataConnectEmulator, getDataConnect } from 'firebase/data-connect';
import { connectorConfig } from '@money-rank/dataconnect';

const dataConnect = getDataConnect(connectorConfig);
connectDataConnectEmulator(dataConnect, 'localhost', 9399);
```

After it's initialized, you can call your Data Connect [queries](#queries) and [mutations](#mutations) from your generated SDK.

# Queries

There are two ways to execute a Data Connect Query using the generated Web SDK:
- Using a Query Reference function, which returns a `QueryRef`
  - The `QueryRef` can be used as an argument to `executeQuery()`, which will execute the Query and return a `QueryPromise`
- Using an action shortcut function, which returns a `QueryPromise`
  - Calling the action shortcut function will execute the Query and return a `QueryPromise`

The following is true for both the action shortcut function and the `QueryRef` function:
- The `QueryPromise` returned will resolve to the result of the Query once it has finished executing
- If the Query accepts arguments, both the action shortcut function and the `QueryRef` function accept a single argument: an object that contains all the required variables (and the optional variables) for the Query
- Both functions can be called with or without passing in a `DataConnect` instance as an argument. If no `DataConnect` argument is passed in, then the generated SDK will call `getDataConnect(connectorConfig)` behind the scenes for you.

Below are examples of how to use the `money-rank-connector` connector's generated functions to execute each query. You can also follow the examples from the [Data Connect documentation](https://firebase.google.com/docs/data-connect/web-sdk#using-queries).

## GetMyProfile
You can execute the `GetMyProfile` query using the following action shortcut function, or by calling `executeQuery()` after calling the following `QueryRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
getMyProfile(options?: ExecuteQueryOptions): QueryPromise<GetMyProfileData, undefined>;

interface GetMyProfileRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (): QueryRef<GetMyProfileData, undefined>;
}
export const getMyProfileRef: GetMyProfileRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `QueryRef` function.
```typescript
getMyProfile(dc: DataConnect, options?: ExecuteQueryOptions): QueryPromise<GetMyProfileData, undefined>;

interface GetMyProfileRef {
  ...
  (dc: DataConnect): QueryRef<GetMyProfileData, undefined>;
}
export const getMyProfileRef: GetMyProfileRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the getMyProfileRef:
```typescript
const name = getMyProfileRef.operationName;
console.log(name);
```

### Variables
The `GetMyProfile` query has no variables.
### Return Type
Recall that executing the `GetMyProfile` query returns a `QueryPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `GetMyProfileData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface GetMyProfileData {
  user?: {
    uid: string;
    email: string;
    preferredName: string;
    classGroup?: StudentClass | null;
    role: UserRole;
    isAdmin: boolean;
    schoolId?: UUIDString | null;
    school?: {
      id: UUIDString;
      name: string;
      city?: string | null;
      state?: string | null;
    } & School_Key;
    avatarId?: ProfessionalAvatar | null;
    avatarUrl?: string | null;
    profileCompleted: boolean;
    capiCoins: number;
    currentPhase: number;
    currentStreak: number;
    lastStreakDate?: DateString | null;
    createdAt: TimestampString;
    updatedAt: TimestampString;
  } & User_Key;
}
```
### Using `GetMyProfile`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, getMyProfile } from '@money-rank/dataconnect';


// Call the `getMyProfile()` function to execute the query.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await getMyProfile();

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await getMyProfile(dataConnect);

console.log(data.user);

// Or, you can use the `Promise` API.
getMyProfile().then((response) => {
  const data = response.data;
  console.log(data.user);
});
```

### Using `GetMyProfile`'s `QueryRef` function

```typescript
import { getDataConnect, executeQuery } from 'firebase/data-connect';
import { connectorConfig, getMyProfileRef } from '@money-rank/dataconnect';


// Call the `getMyProfileRef()` function to get a reference to the query.
const ref = getMyProfileRef();

// You can also pass in a `DataConnect` instance to the `QueryRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = getMyProfileRef(dataConnect);

// Call `executeQuery()` on the reference to execute the query.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeQuery(ref);

console.log(data.user);

// Or, you can use the `Promise` API.
executeQuery(ref).then((response) => {
  const data = response.data;
  console.log(data.user);
});
```

## GetEditorialSeedState
You can execute the `GetEditorialSeedState` query using the following action shortcut function, or by calling `executeQuery()` after calling the following `QueryRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
getEditorialSeedState(options?: ExecuteQueryOptions): QueryPromise<GetEditorialSeedStateData, undefined>;

interface GetEditorialSeedStateRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (): QueryRef<GetEditorialSeedStateData, undefined>;
}
export const getEditorialSeedStateRef: GetEditorialSeedStateRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `QueryRef` function.
```typescript
getEditorialSeedState(dc: DataConnect, options?: ExecuteQueryOptions): QueryPromise<GetEditorialSeedStateData, undefined>;

interface GetEditorialSeedStateRef {
  ...
  (dc: DataConnect): QueryRef<GetEditorialSeedStateData, undefined>;
}
export const getEditorialSeedStateRef: GetEditorialSeedStateRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the getEditorialSeedStateRef:
```typescript
const name = getEditorialSeedStateRef.operationName;
console.log(name);
```

### Variables
The `GetEditorialSeedState` query has no variables.
### Return Type
Recall that executing the `GetEditorialSeedState` query returns a `QueryPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `GetEditorialSeedStateData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface GetEditorialSeedStateData {
  learningModules: ({
    moduleKey: string;
  })[];
  activities: ({
    activityKey: string;
  })[];
}
```
### Using `GetEditorialSeedState`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, getEditorialSeedState } from '@money-rank/dataconnect';


// Call the `getEditorialSeedState()` function to execute the query.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await getEditorialSeedState();

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await getEditorialSeedState(dataConnect);

console.log(data.learningModules);
console.log(data.activities);

// Or, you can use the `Promise` API.
getEditorialSeedState().then((response) => {
  const data = response.data;
  console.log(data.learningModules);
  console.log(data.activities);
});
```

### Using `GetEditorialSeedState`'s `QueryRef` function

```typescript
import { getDataConnect, executeQuery } from 'firebase/data-connect';
import { connectorConfig, getEditorialSeedStateRef } from '@money-rank/dataconnect';


// Call the `getEditorialSeedStateRef()` function to get a reference to the query.
const ref = getEditorialSeedStateRef();

// You can also pass in a `DataConnect` instance to the `QueryRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = getEditorialSeedStateRef(dataConnect);

// Call `executeQuery()` on the reference to execute the query.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeQuery(ref);

console.log(data.learningModules);
console.log(data.activities);

// Or, you can use the `Promise` API.
executeQuery(ref).then((response) => {
  const data = response.data;
  console.log(data.learningModules);
  console.log(data.activities);
});
```

## ListEditorialStudioData
You can execute the `ListEditorialStudioData` query using the following action shortcut function, or by calling `executeQuery()` after calling the following `QueryRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
listEditorialStudioData(options?: ExecuteQueryOptions): QueryPromise<ListEditorialStudioDataData, undefined>;

interface ListEditorialStudioDataRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (): QueryRef<ListEditorialStudioDataData, undefined>;
}
export const listEditorialStudioDataRef: ListEditorialStudioDataRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `QueryRef` function.
```typescript
listEditorialStudioData(dc: DataConnect, options?: ExecuteQueryOptions): QueryPromise<ListEditorialStudioDataData, undefined>;

interface ListEditorialStudioDataRef {
  ...
  (dc: DataConnect): QueryRef<ListEditorialStudioDataData, undefined>;
}
export const listEditorialStudioDataRef: ListEditorialStudioDataRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the listEditorialStudioDataRef:
```typescript
const name = listEditorialStudioDataRef.operationName;
console.log(name);
```

### Variables
The `ListEditorialStudioData` query has no variables.
### Return Type
Recall that executing the `ListEditorialStudioData` query returns a `QueryPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `ListEditorialStudioDataData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface ListEditorialStudioDataData {
  learningModules: ({
    id: UUIDString;
    moduleKey: string;
    phaseNumber: number;
    version: number;
    status: EditorialStatus;
    title: string;
    changeSummary: string;
    payload: unknown;
    createdByUid: string;
    publishedByUid?: string | null;
    publishedAt?: TimestampString | null;
    createdAt: TimestampString;
    updatedAt: TimestampString;
  } & LearningModuleVersion_Key)[];
  activities: ({
    id: UUIDString;
    activityKey: string;
    phaseNumber: number;
    version: number;
    status: EditorialStatus;
    title: string;
    changeSummary: string;
    payload: unknown;
    createdByUid: string;
    publishedByUid?: string | null;
    publishedAt?: TimestampString | null;
    createdAt: TimestampString;
    updatedAt: TimestampString;
  } & ActivityDefinitionVersion_Key)[];
  research: ({
    id: UUIDString;
    activityKey: string;
    factKey: string;
    title: string;
    claim: string;
    sourceUrl: string;
    proposedBy: string;
    status: ResearchReviewStatus;
    reviewNotes?: string | null;
    createdByUid: string;
    reviewedByUid?: string | null;
    reviewedAt?: TimestampString | null;
    createdAt: TimestampString;
    updatedAt: TimestampString;
  } & ResearchReview_Key)[];
  assets: ({
    id: UUIDString;
    entityType: EditorialEntityType;
    entityId: UUIDString;
    assetType: ContentAssetType;
    displayName: string;
    url: string;
    storagePath?: string | null;
    mimeType?: string | null;
    sizeBytes?: Int64String | null;
    sha256?: string | null;
    createdByUid: string;
    createdAt: TimestampString;
  } & ContentAsset_Key)[];
  audit: ({
    id: UUIDString;
    entityType: EditorialEntityType;
    entityId: UUIDString;
    entityKey: string;
    version: number;
    action: string;
    actorUid: string;
    summary: string;
    details?: unknown | null;
    createdAt: TimestampString;
  } & EditorialAuditLog_Key)[];
}
```
### Using `ListEditorialStudioData`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, listEditorialStudioData } from '@money-rank/dataconnect';


// Call the `listEditorialStudioData()` function to execute the query.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await listEditorialStudioData();

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await listEditorialStudioData(dataConnect);

console.log(data.learningModules);
console.log(data.activities);
console.log(data.research);
console.log(data.assets);
console.log(data.audit);

// Or, you can use the `Promise` API.
listEditorialStudioData().then((response) => {
  const data = response.data;
  console.log(data.learningModules);
  console.log(data.activities);
  console.log(data.research);
  console.log(data.assets);
  console.log(data.audit);
});
```

### Using `ListEditorialStudioData`'s `QueryRef` function

```typescript
import { getDataConnect, executeQuery } from 'firebase/data-connect';
import { connectorConfig, listEditorialStudioDataRef } from '@money-rank/dataconnect';


// Call the `listEditorialStudioDataRef()` function to get a reference to the query.
const ref = listEditorialStudioDataRef();

// You can also pass in a `DataConnect` instance to the `QueryRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = listEditorialStudioDataRef(dataConnect);

// Call `executeQuery()` on the reference to execute the query.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeQuery(ref);

console.log(data.learningModules);
console.log(data.activities);
console.log(data.research);
console.log(data.assets);
console.log(data.audit);

// Or, you can use the `Promise` API.
executeQuery(ref).then((response) => {
  const data = response.data;
  console.log(data.learningModules);
  console.log(data.activities);
  console.log(data.research);
  console.log(data.assets);
  console.log(data.audit);
});
```

## GetLearningModuleVersionForEditorial
You can execute the `GetLearningModuleVersionForEditorial` query using the following action shortcut function, or by calling `executeQuery()` after calling the following `QueryRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
getLearningModuleVersionForEditorial(vars: GetLearningModuleVersionForEditorialVariables, options?: ExecuteQueryOptions): QueryPromise<GetLearningModuleVersionForEditorialData, GetLearningModuleVersionForEditorialVariables>;

interface GetLearningModuleVersionForEditorialRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (vars: GetLearningModuleVersionForEditorialVariables): QueryRef<GetLearningModuleVersionForEditorialData, GetLearningModuleVersionForEditorialVariables>;
}
export const getLearningModuleVersionForEditorialRef: GetLearningModuleVersionForEditorialRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `QueryRef` function.
```typescript
getLearningModuleVersionForEditorial(dc: DataConnect, vars: GetLearningModuleVersionForEditorialVariables, options?: ExecuteQueryOptions): QueryPromise<GetLearningModuleVersionForEditorialData, GetLearningModuleVersionForEditorialVariables>;

interface GetLearningModuleVersionForEditorialRef {
  ...
  (dc: DataConnect, vars: GetLearningModuleVersionForEditorialVariables): QueryRef<GetLearningModuleVersionForEditorialData, GetLearningModuleVersionForEditorialVariables>;
}
export const getLearningModuleVersionForEditorialRef: GetLearningModuleVersionForEditorialRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the getLearningModuleVersionForEditorialRef:
```typescript
const name = getLearningModuleVersionForEditorialRef.operationName;
console.log(name);
```

### Variables
The `GetLearningModuleVersionForEditorial` query requires an argument of type `GetLearningModuleVersionForEditorialVariables`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:

```typescript
export interface GetLearningModuleVersionForEditorialVariables {
  versionId: UUIDString;
}
```
### Return Type
Recall that executing the `GetLearningModuleVersionForEditorial` query returns a `QueryPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `GetLearningModuleVersionForEditorialData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface GetLearningModuleVersionForEditorialData {
  learningModuleVersion?: {
    id: UUIDString;
    moduleKey: string;
    phaseNumber: number;
    version: number;
    status: EditorialStatus;
    title: string;
    changeSummary: string;
    payload: unknown;
    createdByUid: string;
    publishedByUid?: string | null;
    publishedAt?: TimestampString | null;
    createdAt: TimestampString;
    updatedAt: TimestampString;
  } & LearningModuleVersion_Key;
}
```
### Using `GetLearningModuleVersionForEditorial`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, getLearningModuleVersionForEditorial, GetLearningModuleVersionForEditorialVariables } from '@money-rank/dataconnect';

// The `GetLearningModuleVersionForEditorial` query requires an argument of type `GetLearningModuleVersionForEditorialVariables`:
const getLearningModuleVersionForEditorialVars: GetLearningModuleVersionForEditorialVariables = {
  versionId: ..., 
};

// Call the `getLearningModuleVersionForEditorial()` function to execute the query.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await getLearningModuleVersionForEditorial(getLearningModuleVersionForEditorialVars);
// Variables can be defined inline as well.
const { data } = await getLearningModuleVersionForEditorial({ versionId: ..., });

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await getLearningModuleVersionForEditorial(dataConnect, getLearningModuleVersionForEditorialVars);

console.log(data.learningModuleVersion);

// Or, you can use the `Promise` API.
getLearningModuleVersionForEditorial(getLearningModuleVersionForEditorialVars).then((response) => {
  const data = response.data;
  console.log(data.learningModuleVersion);
});
```

### Using `GetLearningModuleVersionForEditorial`'s `QueryRef` function

```typescript
import { getDataConnect, executeQuery } from 'firebase/data-connect';
import { connectorConfig, getLearningModuleVersionForEditorialRef, GetLearningModuleVersionForEditorialVariables } from '@money-rank/dataconnect';

// The `GetLearningModuleVersionForEditorial` query requires an argument of type `GetLearningModuleVersionForEditorialVariables`:
const getLearningModuleVersionForEditorialVars: GetLearningModuleVersionForEditorialVariables = {
  versionId: ..., 
};

// Call the `getLearningModuleVersionForEditorialRef()` function to get a reference to the query.
const ref = getLearningModuleVersionForEditorialRef(getLearningModuleVersionForEditorialVars);
// Variables can be defined inline as well.
const ref = getLearningModuleVersionForEditorialRef({ versionId: ..., });

// You can also pass in a `DataConnect` instance to the `QueryRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = getLearningModuleVersionForEditorialRef(dataConnect, getLearningModuleVersionForEditorialVars);

// Call `executeQuery()` on the reference to execute the query.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeQuery(ref);

console.log(data.learningModuleVersion);

// Or, you can use the `Promise` API.
executeQuery(ref).then((response) => {
  const data = response.data;
  console.log(data.learningModuleVersion);
});
```

## GetActivityDefinitionVersionForEditorial
You can execute the `GetActivityDefinitionVersionForEditorial` query using the following action shortcut function, or by calling `executeQuery()` after calling the following `QueryRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
getActivityDefinitionVersionForEditorial(vars: GetActivityDefinitionVersionForEditorialVariables, options?: ExecuteQueryOptions): QueryPromise<GetActivityDefinitionVersionForEditorialData, GetActivityDefinitionVersionForEditorialVariables>;

interface GetActivityDefinitionVersionForEditorialRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (vars: GetActivityDefinitionVersionForEditorialVariables): QueryRef<GetActivityDefinitionVersionForEditorialData, GetActivityDefinitionVersionForEditorialVariables>;
}
export const getActivityDefinitionVersionForEditorialRef: GetActivityDefinitionVersionForEditorialRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `QueryRef` function.
```typescript
getActivityDefinitionVersionForEditorial(dc: DataConnect, vars: GetActivityDefinitionVersionForEditorialVariables, options?: ExecuteQueryOptions): QueryPromise<GetActivityDefinitionVersionForEditorialData, GetActivityDefinitionVersionForEditorialVariables>;

interface GetActivityDefinitionVersionForEditorialRef {
  ...
  (dc: DataConnect, vars: GetActivityDefinitionVersionForEditorialVariables): QueryRef<GetActivityDefinitionVersionForEditorialData, GetActivityDefinitionVersionForEditorialVariables>;
}
export const getActivityDefinitionVersionForEditorialRef: GetActivityDefinitionVersionForEditorialRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the getActivityDefinitionVersionForEditorialRef:
```typescript
const name = getActivityDefinitionVersionForEditorialRef.operationName;
console.log(name);
```

### Variables
The `GetActivityDefinitionVersionForEditorial` query requires an argument of type `GetActivityDefinitionVersionForEditorialVariables`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:

```typescript
export interface GetActivityDefinitionVersionForEditorialVariables {
  versionId: UUIDString;
}
```
### Return Type
Recall that executing the `GetActivityDefinitionVersionForEditorial` query returns a `QueryPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `GetActivityDefinitionVersionForEditorialData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface GetActivityDefinitionVersionForEditorialData {
  activityDefinitionVersion?: {
    id: UUIDString;
    activityKey: string;
    phaseNumber: number;
    version: number;
    status: EditorialStatus;
    title: string;
    changeSummary: string;
    payload: unknown;
    createdByUid: string;
    publishedByUid?: string | null;
    publishedAt?: TimestampString | null;
    createdAt: TimestampString;
    updatedAt: TimestampString;
  } & ActivityDefinitionVersion_Key;
}
```
### Using `GetActivityDefinitionVersionForEditorial`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, getActivityDefinitionVersionForEditorial, GetActivityDefinitionVersionForEditorialVariables } from '@money-rank/dataconnect';

// The `GetActivityDefinitionVersionForEditorial` query requires an argument of type `GetActivityDefinitionVersionForEditorialVariables`:
const getActivityDefinitionVersionForEditorialVars: GetActivityDefinitionVersionForEditorialVariables = {
  versionId: ..., 
};

// Call the `getActivityDefinitionVersionForEditorial()` function to execute the query.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await getActivityDefinitionVersionForEditorial(getActivityDefinitionVersionForEditorialVars);
// Variables can be defined inline as well.
const { data } = await getActivityDefinitionVersionForEditorial({ versionId: ..., });

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await getActivityDefinitionVersionForEditorial(dataConnect, getActivityDefinitionVersionForEditorialVars);

console.log(data.activityDefinitionVersion);

// Or, you can use the `Promise` API.
getActivityDefinitionVersionForEditorial(getActivityDefinitionVersionForEditorialVars).then((response) => {
  const data = response.data;
  console.log(data.activityDefinitionVersion);
});
```

### Using `GetActivityDefinitionVersionForEditorial`'s `QueryRef` function

```typescript
import { getDataConnect, executeQuery } from 'firebase/data-connect';
import { connectorConfig, getActivityDefinitionVersionForEditorialRef, GetActivityDefinitionVersionForEditorialVariables } from '@money-rank/dataconnect';

// The `GetActivityDefinitionVersionForEditorial` query requires an argument of type `GetActivityDefinitionVersionForEditorialVariables`:
const getActivityDefinitionVersionForEditorialVars: GetActivityDefinitionVersionForEditorialVariables = {
  versionId: ..., 
};

// Call the `getActivityDefinitionVersionForEditorialRef()` function to get a reference to the query.
const ref = getActivityDefinitionVersionForEditorialRef(getActivityDefinitionVersionForEditorialVars);
// Variables can be defined inline as well.
const ref = getActivityDefinitionVersionForEditorialRef({ versionId: ..., });

// You can also pass in a `DataConnect` instance to the `QueryRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = getActivityDefinitionVersionForEditorialRef(dataConnect, getActivityDefinitionVersionForEditorialVars);

// Call `executeQuery()` on the reference to execute the query.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeQuery(ref);

console.log(data.activityDefinitionVersion);

// Or, you can use the `Promise` API.
executeQuery(ref).then((response) => {
  const data = response.data;
  console.log(data.activityDefinitionVersion);
});
```

## GetPublishedLearningModuleForStudent
You can execute the `GetPublishedLearningModuleForStudent` query using the following action shortcut function, or by calling `executeQuery()` after calling the following `QueryRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
getPublishedLearningModuleForStudent(vars: GetPublishedLearningModuleForStudentVariables, options?: ExecuteQueryOptions): QueryPromise<GetPublishedLearningModuleForStudentData, GetPublishedLearningModuleForStudentVariables>;

interface GetPublishedLearningModuleForStudentRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (vars: GetPublishedLearningModuleForStudentVariables): QueryRef<GetPublishedLearningModuleForStudentData, GetPublishedLearningModuleForStudentVariables>;
}
export const getPublishedLearningModuleForStudentRef: GetPublishedLearningModuleForStudentRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `QueryRef` function.
```typescript
getPublishedLearningModuleForStudent(dc: DataConnect, vars: GetPublishedLearningModuleForStudentVariables, options?: ExecuteQueryOptions): QueryPromise<GetPublishedLearningModuleForStudentData, GetPublishedLearningModuleForStudentVariables>;

interface GetPublishedLearningModuleForStudentRef {
  ...
  (dc: DataConnect, vars: GetPublishedLearningModuleForStudentVariables): QueryRef<GetPublishedLearningModuleForStudentData, GetPublishedLearningModuleForStudentVariables>;
}
export const getPublishedLearningModuleForStudentRef: GetPublishedLearningModuleForStudentRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the getPublishedLearningModuleForStudentRef:
```typescript
const name = getPublishedLearningModuleForStudentRef.operationName;
console.log(name);
```

### Variables
The `GetPublishedLearningModuleForStudent` query requires an argument of type `GetPublishedLearningModuleForStudentVariables`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:

```typescript
export interface GetPublishedLearningModuleForStudentVariables {
  moduleKey: string;
}
```
### Return Type
Recall that executing the `GetPublishedLearningModuleForStudent` query returns a `QueryPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `GetPublishedLearningModuleForStudentData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface GetPublishedLearningModuleForStudentData {
  learningModuleVersions: ({
    id: UUIDString;
    moduleKey: string;
    phaseNumber: number;
    version: number;
    title: string;
    payload: unknown;
    publishedAt?: TimestampString | null;
  } & LearningModuleVersion_Key)[];
}
```
### Using `GetPublishedLearningModuleForStudent`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, getPublishedLearningModuleForStudent, GetPublishedLearningModuleForStudentVariables } from '@money-rank/dataconnect';

// The `GetPublishedLearningModuleForStudent` query requires an argument of type `GetPublishedLearningModuleForStudentVariables`:
const getPublishedLearningModuleForStudentVars: GetPublishedLearningModuleForStudentVariables = {
  moduleKey: ..., 
};

// Call the `getPublishedLearningModuleForStudent()` function to execute the query.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await getPublishedLearningModuleForStudent(getPublishedLearningModuleForStudentVars);
// Variables can be defined inline as well.
const { data } = await getPublishedLearningModuleForStudent({ moduleKey: ..., });

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await getPublishedLearningModuleForStudent(dataConnect, getPublishedLearningModuleForStudentVars);

console.log(data.learningModuleVersions);

// Or, you can use the `Promise` API.
getPublishedLearningModuleForStudent(getPublishedLearningModuleForStudentVars).then((response) => {
  const data = response.data;
  console.log(data.learningModuleVersions);
});
```

### Using `GetPublishedLearningModuleForStudent`'s `QueryRef` function

```typescript
import { getDataConnect, executeQuery } from 'firebase/data-connect';
import { connectorConfig, getPublishedLearningModuleForStudentRef, GetPublishedLearningModuleForStudentVariables } from '@money-rank/dataconnect';

// The `GetPublishedLearningModuleForStudent` query requires an argument of type `GetPublishedLearningModuleForStudentVariables`:
const getPublishedLearningModuleForStudentVars: GetPublishedLearningModuleForStudentVariables = {
  moduleKey: ..., 
};

// Call the `getPublishedLearningModuleForStudentRef()` function to get a reference to the query.
const ref = getPublishedLearningModuleForStudentRef(getPublishedLearningModuleForStudentVars);
// Variables can be defined inline as well.
const ref = getPublishedLearningModuleForStudentRef({ moduleKey: ..., });

// You can also pass in a `DataConnect` instance to the `QueryRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = getPublishedLearningModuleForStudentRef(dataConnect, getPublishedLearningModuleForStudentVars);

// Call `executeQuery()` on the reference to execute the query.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeQuery(ref);

console.log(data.learningModuleVersions);

// Or, you can use the `Promise` API.
executeQuery(ref).then((response) => {
  const data = response.data;
  console.log(data.learningModuleVersions);
});
```

## GetPublishedActivityDefinitionForSession
You can execute the `GetPublishedActivityDefinitionForSession` query using the following action shortcut function, or by calling `executeQuery()` after calling the following `QueryRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
getPublishedActivityDefinitionForSession(vars: GetPublishedActivityDefinitionForSessionVariables, options?: ExecuteQueryOptions): QueryPromise<GetPublishedActivityDefinitionForSessionData, GetPublishedActivityDefinitionForSessionVariables>;

interface GetPublishedActivityDefinitionForSessionRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (vars: GetPublishedActivityDefinitionForSessionVariables): QueryRef<GetPublishedActivityDefinitionForSessionData, GetPublishedActivityDefinitionForSessionVariables>;
}
export const getPublishedActivityDefinitionForSessionRef: GetPublishedActivityDefinitionForSessionRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `QueryRef` function.
```typescript
getPublishedActivityDefinitionForSession(dc: DataConnect, vars: GetPublishedActivityDefinitionForSessionVariables, options?: ExecuteQueryOptions): QueryPromise<GetPublishedActivityDefinitionForSessionData, GetPublishedActivityDefinitionForSessionVariables>;

interface GetPublishedActivityDefinitionForSessionRef {
  ...
  (dc: DataConnect, vars: GetPublishedActivityDefinitionForSessionVariables): QueryRef<GetPublishedActivityDefinitionForSessionData, GetPublishedActivityDefinitionForSessionVariables>;
}
export const getPublishedActivityDefinitionForSessionRef: GetPublishedActivityDefinitionForSessionRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the getPublishedActivityDefinitionForSessionRef:
```typescript
const name = getPublishedActivityDefinitionForSessionRef.operationName;
console.log(name);
```

### Variables
The `GetPublishedActivityDefinitionForSession` query requires an argument of type `GetPublishedActivityDefinitionForSessionVariables`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:

```typescript
export interface GetPublishedActivityDefinitionForSessionVariables {
  activityKey: string;
}
```
### Return Type
Recall that executing the `GetPublishedActivityDefinitionForSession` query returns a `QueryPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `GetPublishedActivityDefinitionForSessionData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface GetPublishedActivityDefinitionForSessionData {
  activityDefinitionVersions: ({
    id: UUIDString;
    activityKey: string;
    phaseNumber: number;
    version: number;
    title: string;
    payload: unknown;
    publishedAt?: TimestampString | null;
  } & ActivityDefinitionVersion_Key)[];
}
```
### Using `GetPublishedActivityDefinitionForSession`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, getPublishedActivityDefinitionForSession, GetPublishedActivityDefinitionForSessionVariables } from '@money-rank/dataconnect';

// The `GetPublishedActivityDefinitionForSession` query requires an argument of type `GetPublishedActivityDefinitionForSessionVariables`:
const getPublishedActivityDefinitionForSessionVars: GetPublishedActivityDefinitionForSessionVariables = {
  activityKey: ..., 
};

// Call the `getPublishedActivityDefinitionForSession()` function to execute the query.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await getPublishedActivityDefinitionForSession(getPublishedActivityDefinitionForSessionVars);
// Variables can be defined inline as well.
const { data } = await getPublishedActivityDefinitionForSession({ activityKey: ..., });

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await getPublishedActivityDefinitionForSession(dataConnect, getPublishedActivityDefinitionForSessionVars);

console.log(data.activityDefinitionVersions);

// Or, you can use the `Promise` API.
getPublishedActivityDefinitionForSession(getPublishedActivityDefinitionForSessionVars).then((response) => {
  const data = response.data;
  console.log(data.activityDefinitionVersions);
});
```

### Using `GetPublishedActivityDefinitionForSession`'s `QueryRef` function

```typescript
import { getDataConnect, executeQuery } from 'firebase/data-connect';
import { connectorConfig, getPublishedActivityDefinitionForSessionRef, GetPublishedActivityDefinitionForSessionVariables } from '@money-rank/dataconnect';

// The `GetPublishedActivityDefinitionForSession` query requires an argument of type `GetPublishedActivityDefinitionForSessionVariables`:
const getPublishedActivityDefinitionForSessionVars: GetPublishedActivityDefinitionForSessionVariables = {
  activityKey: ..., 
};

// Call the `getPublishedActivityDefinitionForSessionRef()` function to get a reference to the query.
const ref = getPublishedActivityDefinitionForSessionRef(getPublishedActivityDefinitionForSessionVars);
// Variables can be defined inline as well.
const ref = getPublishedActivityDefinitionForSessionRef({ activityKey: ..., });

// You can also pass in a `DataConnect` instance to the `QueryRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = getPublishedActivityDefinitionForSessionRef(dataConnect, getPublishedActivityDefinitionForSessionVars);

// Call `executeQuery()` on the reference to execute the query.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeQuery(ref);

console.log(data.activityDefinitionVersions);

// Or, you can use the `Promise` API.
executeQuery(ref).then((response) => {
  const data = response.data;
  console.log(data.activityDefinitionVersions);
});
```

## ListMyProgress
You can execute the `ListMyProgress` query using the following action shortcut function, or by calling `executeQuery()` after calling the following `QueryRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
listMyProgress(options?: ExecuteQueryOptions): QueryPromise<ListMyProgressData, undefined>;

interface ListMyProgressRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (): QueryRef<ListMyProgressData, undefined>;
}
export const listMyProgressRef: ListMyProgressRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `QueryRef` function.
```typescript
listMyProgress(dc: DataConnect, options?: ExecuteQueryOptions): QueryPromise<ListMyProgressData, undefined>;

interface ListMyProgressRef {
  ...
  (dc: DataConnect): QueryRef<ListMyProgressData, undefined>;
}
export const listMyProgressRef: ListMyProgressRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the listMyProgressRef:
```typescript
const name = listMyProgressRef.operationName;
console.log(name);
```

### Variables
The `ListMyProgress` query has no variables.
### Return Type
Recall that executing the `ListMyProgress` query returns a `QueryPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `ListMyProgressData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface ListMyProgressData {
  studentProgressEntries: ({
    phaseNumber: number;
    status: ProgressStatus;
    score: number;
    attempts: number;
    correctAnswers: number;
    wrongAnswers: number;
    startedAt?: TimestampString | null;
    completedAt?: TimestampString | null;
    updatedAt: TimestampString;
  })[];
}
```
### Using `ListMyProgress`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, listMyProgress } from '@money-rank/dataconnect';


// Call the `listMyProgress()` function to execute the query.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await listMyProgress();

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await listMyProgress(dataConnect);

console.log(data.studentProgressEntries);

// Or, you can use the `Promise` API.
listMyProgress().then((response) => {
  const data = response.data;
  console.log(data.studentProgressEntries);
});
```

### Using `ListMyProgress`'s `QueryRef` function

```typescript
import { getDataConnect, executeQuery } from 'firebase/data-connect';
import { connectorConfig, listMyProgressRef } from '@money-rank/dataconnect';


// Call the `listMyProgressRef()` function to get a reference to the query.
const ref = listMyProgressRef();

// You can also pass in a `DataConnect` instance to the `QueryRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = listMyProgressRef(dataConnect);

// Call `executeQuery()` on the reference to execute the query.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeQuery(ref);

console.log(data.studentProgressEntries);

// Or, you can use the `Promise` API.
executeQuery(ref).then((response) => {
  const data = response.data;
  console.log(data.studentProgressEntries);
});
```

## ListMyCapiCoinTransactions
You can execute the `ListMyCapiCoinTransactions` query using the following action shortcut function, or by calling `executeQuery()` after calling the following `QueryRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
listMyCapiCoinTransactions(vars?: ListMyCapiCoinTransactionsVariables, options?: ExecuteQueryOptions): QueryPromise<ListMyCapiCoinTransactionsData, ListMyCapiCoinTransactionsVariables>;

interface ListMyCapiCoinTransactionsRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (vars?: ListMyCapiCoinTransactionsVariables): QueryRef<ListMyCapiCoinTransactionsData, ListMyCapiCoinTransactionsVariables>;
}
export const listMyCapiCoinTransactionsRef: ListMyCapiCoinTransactionsRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `QueryRef` function.
```typescript
listMyCapiCoinTransactions(dc: DataConnect, vars?: ListMyCapiCoinTransactionsVariables, options?: ExecuteQueryOptions): QueryPromise<ListMyCapiCoinTransactionsData, ListMyCapiCoinTransactionsVariables>;

interface ListMyCapiCoinTransactionsRef {
  ...
  (dc: DataConnect, vars?: ListMyCapiCoinTransactionsVariables): QueryRef<ListMyCapiCoinTransactionsData, ListMyCapiCoinTransactionsVariables>;
}
export const listMyCapiCoinTransactionsRef: ListMyCapiCoinTransactionsRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the listMyCapiCoinTransactionsRef:
```typescript
const name = listMyCapiCoinTransactionsRef.operationName;
console.log(name);
```

### Variables
The `ListMyCapiCoinTransactions` query has an optional argument of type `ListMyCapiCoinTransactionsVariables`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:

```typescript
export interface ListMyCapiCoinTransactionsVariables {
  offset?: number | null;
}
```
### Return Type
Recall that executing the `ListMyCapiCoinTransactions` query returns a `QueryPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `ListMyCapiCoinTransactionsData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface ListMyCapiCoinTransactionsData {
  capiCoinTransactions: ({
    id: UUIDString;
    attemptId?: UUIDString | null;
    amount: number;
    baseAmount: number;
    streakMultiplierPercent: number;
    streakBonus: number;
    transactionType: CapiCoinTransactionType;
    reason: string;
    sourceId?: string | null;
    phaseNumber?: number | null;
    classGroup?: StudentClass | null;
    competitionPeriodId?: UUIDString | null;
    competitionWeek?: DateString | null;
    createdAt: TimestampString;
  } & CapiCoinTransaction_Key)[];
}
```
### Using `ListMyCapiCoinTransactions`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, listMyCapiCoinTransactions, ListMyCapiCoinTransactionsVariables } from '@money-rank/dataconnect';

// The `ListMyCapiCoinTransactions` query has an optional argument of type `ListMyCapiCoinTransactionsVariables`:
const listMyCapiCoinTransactionsVars: ListMyCapiCoinTransactionsVariables = {
  offset: ..., // optional
};

// Call the `listMyCapiCoinTransactions()` function to execute the query.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await listMyCapiCoinTransactions(listMyCapiCoinTransactionsVars);
// Variables can be defined inline as well.
const { data } = await listMyCapiCoinTransactions({ offset: ..., });
// Since all variables are optional for this query, you can omit the `ListMyCapiCoinTransactionsVariables` argument.
const { data } = await listMyCapiCoinTransactions();

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await listMyCapiCoinTransactions(dataConnect, listMyCapiCoinTransactionsVars);

console.log(data.capiCoinTransactions);

// Or, you can use the `Promise` API.
listMyCapiCoinTransactions(listMyCapiCoinTransactionsVars).then((response) => {
  const data = response.data;
  console.log(data.capiCoinTransactions);
});
```

### Using `ListMyCapiCoinTransactions`'s `QueryRef` function

```typescript
import { getDataConnect, executeQuery } from 'firebase/data-connect';
import { connectorConfig, listMyCapiCoinTransactionsRef, ListMyCapiCoinTransactionsVariables } from '@money-rank/dataconnect';

// The `ListMyCapiCoinTransactions` query has an optional argument of type `ListMyCapiCoinTransactionsVariables`:
const listMyCapiCoinTransactionsVars: ListMyCapiCoinTransactionsVariables = {
  offset: ..., // optional
};

// Call the `listMyCapiCoinTransactionsRef()` function to get a reference to the query.
const ref = listMyCapiCoinTransactionsRef(listMyCapiCoinTransactionsVars);
// Variables can be defined inline as well.
const ref = listMyCapiCoinTransactionsRef({ offset: ..., });
// Since all variables are optional for this query, you can omit the `ListMyCapiCoinTransactionsVariables` argument.
const ref = listMyCapiCoinTransactionsRef();

// You can also pass in a `DataConnect` instance to the `QueryRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = listMyCapiCoinTransactionsRef(dataConnect, listMyCapiCoinTransactionsVars);

// Call `executeQuery()` on the reference to execute the query.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeQuery(ref);

console.log(data.capiCoinTransactions);

// Or, you can use the `Promise` API.
executeQuery(ref).then((response) => {
  const data = response.data;
  console.log(data.capiCoinTransactions);
});
```

## GetMyCapiCoinTransactionBySource
You can execute the `GetMyCapiCoinTransactionBySource` query using the following action shortcut function, or by calling `executeQuery()` after calling the following `QueryRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
getMyCapiCoinTransactionBySource(vars: GetMyCapiCoinTransactionBySourceVariables, options?: ExecuteQueryOptions): QueryPromise<GetMyCapiCoinTransactionBySourceData, GetMyCapiCoinTransactionBySourceVariables>;

interface GetMyCapiCoinTransactionBySourceRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (vars: GetMyCapiCoinTransactionBySourceVariables): QueryRef<GetMyCapiCoinTransactionBySourceData, GetMyCapiCoinTransactionBySourceVariables>;
}
export const getMyCapiCoinTransactionBySourceRef: GetMyCapiCoinTransactionBySourceRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `QueryRef` function.
```typescript
getMyCapiCoinTransactionBySource(dc: DataConnect, vars: GetMyCapiCoinTransactionBySourceVariables, options?: ExecuteQueryOptions): QueryPromise<GetMyCapiCoinTransactionBySourceData, GetMyCapiCoinTransactionBySourceVariables>;

interface GetMyCapiCoinTransactionBySourceRef {
  ...
  (dc: DataConnect, vars: GetMyCapiCoinTransactionBySourceVariables): QueryRef<GetMyCapiCoinTransactionBySourceData, GetMyCapiCoinTransactionBySourceVariables>;
}
export const getMyCapiCoinTransactionBySourceRef: GetMyCapiCoinTransactionBySourceRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the getMyCapiCoinTransactionBySourceRef:
```typescript
const name = getMyCapiCoinTransactionBySourceRef.operationName;
console.log(name);
```

### Variables
The `GetMyCapiCoinTransactionBySource` query requires an argument of type `GetMyCapiCoinTransactionBySourceVariables`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:

```typescript
export interface GetMyCapiCoinTransactionBySourceVariables {
  sourceId: string;
}
```
### Return Type
Recall that executing the `GetMyCapiCoinTransactionBySource` query returns a `QueryPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `GetMyCapiCoinTransactionBySourceData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface GetMyCapiCoinTransactionBySourceData {
  capiCoinTransactions: ({
    id: UUIDString;
    amount: number;
    baseAmount: number;
    streakMultiplierPercent: number;
    streakBonus: number;
    transactionType: CapiCoinTransactionType;
    sourceId?: string | null;
    phaseNumber?: number | null;
    competitionPeriodId?: UUIDString | null;
    createdAt: TimestampString;
  } & CapiCoinTransaction_Key)[];
}
```
### Using `GetMyCapiCoinTransactionBySource`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, getMyCapiCoinTransactionBySource, GetMyCapiCoinTransactionBySourceVariables } from '@money-rank/dataconnect';

// The `GetMyCapiCoinTransactionBySource` query requires an argument of type `GetMyCapiCoinTransactionBySourceVariables`:
const getMyCapiCoinTransactionBySourceVars: GetMyCapiCoinTransactionBySourceVariables = {
  sourceId: ..., 
};

// Call the `getMyCapiCoinTransactionBySource()` function to execute the query.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await getMyCapiCoinTransactionBySource(getMyCapiCoinTransactionBySourceVars);
// Variables can be defined inline as well.
const { data } = await getMyCapiCoinTransactionBySource({ sourceId: ..., });

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await getMyCapiCoinTransactionBySource(dataConnect, getMyCapiCoinTransactionBySourceVars);

console.log(data.capiCoinTransactions);

// Or, you can use the `Promise` API.
getMyCapiCoinTransactionBySource(getMyCapiCoinTransactionBySourceVars).then((response) => {
  const data = response.data;
  console.log(data.capiCoinTransactions);
});
```

### Using `GetMyCapiCoinTransactionBySource`'s `QueryRef` function

```typescript
import { getDataConnect, executeQuery } from 'firebase/data-connect';
import { connectorConfig, getMyCapiCoinTransactionBySourceRef, GetMyCapiCoinTransactionBySourceVariables } from '@money-rank/dataconnect';

// The `GetMyCapiCoinTransactionBySource` query requires an argument of type `GetMyCapiCoinTransactionBySourceVariables`:
const getMyCapiCoinTransactionBySourceVars: GetMyCapiCoinTransactionBySourceVariables = {
  sourceId: ..., 
};

// Call the `getMyCapiCoinTransactionBySourceRef()` function to get a reference to the query.
const ref = getMyCapiCoinTransactionBySourceRef(getMyCapiCoinTransactionBySourceVars);
// Variables can be defined inline as well.
const ref = getMyCapiCoinTransactionBySourceRef({ sourceId: ..., });

// You can also pass in a `DataConnect` instance to the `QueryRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = getMyCapiCoinTransactionBySourceRef(dataConnect, getMyCapiCoinTransactionBySourceVars);

// Call `executeQuery()` on the reference to execute the query.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeQuery(ref);

console.log(data.capiCoinTransactions);

// Or, you can use the `Promise` API.
executeQuery(ref).then((response) => {
  const data = response.data;
  console.log(data.capiCoinTransactions);
});
```

## GetMyActivityAttempt
You can execute the `GetMyActivityAttempt` query using the following action shortcut function, or by calling `executeQuery()` after calling the following `QueryRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
getMyActivityAttempt(vars: GetMyActivityAttemptVariables, options?: ExecuteQueryOptions): QueryPromise<GetMyActivityAttemptData, GetMyActivityAttemptVariables>;

interface GetMyActivityAttemptRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (vars: GetMyActivityAttemptVariables): QueryRef<GetMyActivityAttemptData, GetMyActivityAttemptVariables>;
}
export const getMyActivityAttemptRef: GetMyActivityAttemptRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `QueryRef` function.
```typescript
getMyActivityAttempt(dc: DataConnect, vars: GetMyActivityAttemptVariables, options?: ExecuteQueryOptions): QueryPromise<GetMyActivityAttemptData, GetMyActivityAttemptVariables>;

interface GetMyActivityAttemptRef {
  ...
  (dc: DataConnect, vars: GetMyActivityAttemptVariables): QueryRef<GetMyActivityAttemptData, GetMyActivityAttemptVariables>;
}
export const getMyActivityAttemptRef: GetMyActivityAttemptRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the getMyActivityAttemptRef:
```typescript
const name = getMyActivityAttemptRef.operationName;
console.log(name);
```

### Variables
The `GetMyActivityAttempt` query requires an argument of type `GetMyActivityAttemptVariables`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:

```typescript
export interface GetMyActivityAttemptVariables {
  attemptId: UUIDString;
}
```
### Return Type
Recall that executing the `GetMyActivityAttempt` query returns a `QueryPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `GetMyActivityAttemptData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface GetMyActivityAttemptData {
  activityAttempts: ({
    id: UUIDString;
    activityId: string;
    phaseNumber: number;
    score: number;
    correctAnswers: number;
    wrongAnswers: number;
    passed: boolean;
    firstCompletion: boolean;
    rewardBase: number;
    streakMultiplierPercent: number;
    streakBonus: number;
    rewardAmount: number;
    rewardLimitReached: boolean;
    rewardSuppressionReason: RewardSuppressionReason;
    createdAt: TimestampString;
  } & ActivityAttempt_Key)[];
}
```
### Using `GetMyActivityAttempt`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, getMyActivityAttempt, GetMyActivityAttemptVariables } from '@money-rank/dataconnect';

// The `GetMyActivityAttempt` query requires an argument of type `GetMyActivityAttemptVariables`:
const getMyActivityAttemptVars: GetMyActivityAttemptVariables = {
  attemptId: ..., 
};

// Call the `getMyActivityAttempt()` function to execute the query.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await getMyActivityAttempt(getMyActivityAttemptVars);
// Variables can be defined inline as well.
const { data } = await getMyActivityAttempt({ attemptId: ..., });

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await getMyActivityAttempt(dataConnect, getMyActivityAttemptVars);

console.log(data.activityAttempts);

// Or, you can use the `Promise` API.
getMyActivityAttempt(getMyActivityAttemptVars).then((response) => {
  const data = response.data;
  console.log(data.activityAttempts);
});
```

### Using `GetMyActivityAttempt`'s `QueryRef` function

```typescript
import { getDataConnect, executeQuery } from 'firebase/data-connect';
import { connectorConfig, getMyActivityAttemptRef, GetMyActivityAttemptVariables } from '@money-rank/dataconnect';

// The `GetMyActivityAttempt` query requires an argument of type `GetMyActivityAttemptVariables`:
const getMyActivityAttemptVars: GetMyActivityAttemptVariables = {
  attemptId: ..., 
};

// Call the `getMyActivityAttemptRef()` function to get a reference to the query.
const ref = getMyActivityAttemptRef(getMyActivityAttemptVars);
// Variables can be defined inline as well.
const ref = getMyActivityAttemptRef({ attemptId: ..., });

// You can also pass in a `DataConnect` instance to the `QueryRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = getMyActivityAttemptRef(dataConnect, getMyActivityAttemptVars);

// Call `executeQuery()` on the reference to execute the query.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeQuery(ref);

console.log(data.activityAttempts);

// Or, you can use the `Promise` API.
executeQuery(ref).then((response) => {
  const data = response.data;
  console.log(data.activityAttempts);
});
```

## GetAuthoritativeActivitySession
You can execute the `GetAuthoritativeActivitySession` query using the following action shortcut function, or by calling `executeQuery()` after calling the following `QueryRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
getAuthoritativeActivitySession(vars: GetAuthoritativeActivitySessionVariables, options?: ExecuteQueryOptions): QueryPromise<GetAuthoritativeActivitySessionData, GetAuthoritativeActivitySessionVariables>;

interface GetAuthoritativeActivitySessionRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (vars: GetAuthoritativeActivitySessionVariables): QueryRef<GetAuthoritativeActivitySessionData, GetAuthoritativeActivitySessionVariables>;
}
export const getAuthoritativeActivitySessionRef: GetAuthoritativeActivitySessionRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `QueryRef` function.
```typescript
getAuthoritativeActivitySession(dc: DataConnect, vars: GetAuthoritativeActivitySessionVariables, options?: ExecuteQueryOptions): QueryPromise<GetAuthoritativeActivitySessionData, GetAuthoritativeActivitySessionVariables>;

interface GetAuthoritativeActivitySessionRef {
  ...
  (dc: DataConnect, vars: GetAuthoritativeActivitySessionVariables): QueryRef<GetAuthoritativeActivitySessionData, GetAuthoritativeActivitySessionVariables>;
}
export const getAuthoritativeActivitySessionRef: GetAuthoritativeActivitySessionRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the getAuthoritativeActivitySessionRef:
```typescript
const name = getAuthoritativeActivitySessionRef.operationName;
console.log(name);
```

### Variables
The `GetAuthoritativeActivitySession` query requires an argument of type `GetAuthoritativeActivitySessionVariables`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:

```typescript
export interface GetAuthoritativeActivitySessionVariables {
  sessionId: UUIDString;
}
```
### Return Type
Recall that executing the `GetAuthoritativeActivitySession` query returns a `QueryPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `GetAuthoritativeActivitySessionData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface GetAuthoritativeActivitySessionData {
  activitySession?: {
    id: UUIDString;
    userUid: string;
    activityId: string;
    phaseNumber: number;
    variantId?: string | null;
    contentVersion: string;
    publicPayload: unknown;
    answerKey: unknown;
    status: ActivitySessionStatus;
    isTest: boolean;
    testRunId?: UUIDString | null;
    expiresAt: TimestampString;
    submittedAt?: TimestampString | null;
    createdAt: TimestampString;
  } & ActivitySession_Key;
}
```
### Using `GetAuthoritativeActivitySession`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, getAuthoritativeActivitySession, GetAuthoritativeActivitySessionVariables } from '@money-rank/dataconnect';

// The `GetAuthoritativeActivitySession` query requires an argument of type `GetAuthoritativeActivitySessionVariables`:
const getAuthoritativeActivitySessionVars: GetAuthoritativeActivitySessionVariables = {
  sessionId: ..., 
};

// Call the `getAuthoritativeActivitySession()` function to execute the query.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await getAuthoritativeActivitySession(getAuthoritativeActivitySessionVars);
// Variables can be defined inline as well.
const { data } = await getAuthoritativeActivitySession({ sessionId: ..., });

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await getAuthoritativeActivitySession(dataConnect, getAuthoritativeActivitySessionVars);

console.log(data.activitySession);

// Or, you can use the `Promise` API.
getAuthoritativeActivitySession(getAuthoritativeActivitySessionVars).then((response) => {
  const data = response.data;
  console.log(data.activitySession);
});
```

### Using `GetAuthoritativeActivitySession`'s `QueryRef` function

```typescript
import { getDataConnect, executeQuery } from 'firebase/data-connect';
import { connectorConfig, getAuthoritativeActivitySessionRef, GetAuthoritativeActivitySessionVariables } from '@money-rank/dataconnect';

// The `GetAuthoritativeActivitySession` query requires an argument of type `GetAuthoritativeActivitySessionVariables`:
const getAuthoritativeActivitySessionVars: GetAuthoritativeActivitySessionVariables = {
  sessionId: ..., 
};

// Call the `getAuthoritativeActivitySessionRef()` function to get a reference to the query.
const ref = getAuthoritativeActivitySessionRef(getAuthoritativeActivitySessionVars);
// Variables can be defined inline as well.
const ref = getAuthoritativeActivitySessionRef({ sessionId: ..., });

// You can also pass in a `DataConnect` instance to the `QueryRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = getAuthoritativeActivitySessionRef(dataConnect, getAuthoritativeActivitySessionVars);

// Call `executeQuery()` on the reference to execute the query.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeQuery(ref);

console.log(data.activitySession);

// Or, you can use the `Promise` API.
executeQuery(ref).then((response) => {
  const data = response.data;
  console.log(data.activitySession);
});
```

## GetAuthoritativeActivityResult
You can execute the `GetAuthoritativeActivityResult` query using the following action shortcut function, or by calling `executeQuery()` after calling the following `QueryRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
getAuthoritativeActivityResult(vars: GetAuthoritativeActivityResultVariables, options?: ExecuteQueryOptions): QueryPromise<GetAuthoritativeActivityResultData, GetAuthoritativeActivityResultVariables>;

interface GetAuthoritativeActivityResultRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (vars: GetAuthoritativeActivityResultVariables): QueryRef<GetAuthoritativeActivityResultData, GetAuthoritativeActivityResultVariables>;
}
export const getAuthoritativeActivityResultRef: GetAuthoritativeActivityResultRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `QueryRef` function.
```typescript
getAuthoritativeActivityResult(dc: DataConnect, vars: GetAuthoritativeActivityResultVariables, options?: ExecuteQueryOptions): QueryPromise<GetAuthoritativeActivityResultData, GetAuthoritativeActivityResultVariables>;

interface GetAuthoritativeActivityResultRef {
  ...
  (dc: DataConnect, vars: GetAuthoritativeActivityResultVariables): QueryRef<GetAuthoritativeActivityResultData, GetAuthoritativeActivityResultVariables>;
}
export const getAuthoritativeActivityResultRef: GetAuthoritativeActivityResultRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the getAuthoritativeActivityResultRef:
```typescript
const name = getAuthoritativeActivityResultRef.operationName;
console.log(name);
```

### Variables
The `GetAuthoritativeActivityResult` query requires an argument of type `GetAuthoritativeActivityResultVariables`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:

```typescript
export interface GetAuthoritativeActivityResultVariables {
  sessionId: UUIDString;
}
```
### Return Type
Recall that executing the `GetAuthoritativeActivityResult` query returns a `QueryPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `GetAuthoritativeActivityResultData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface GetAuthoritativeActivityResultData {
  activityAttempts: ({
    id: UUIDString;
    activityId: string;
    phaseNumber: number;
    score: number;
    correctAnswers: number;
    wrongAnswers: number;
    passed: boolean;
    firstCompletion: boolean;
    rewardBase: number;
    streakMultiplierPercent: number;
    streakBonus: number;
    rewardAmount: number;
    rewardLimitReached: boolean;
    rewardSuppressionReason: RewardSuppressionReason;
    isTest: boolean;
    testRunId?: UUIDString | null;
    createdAt: TimestampString;
    user: {
      capiCoins: number;
      currentStreak: number;
    };
  } & ActivityAttempt_Key)[];
}
```
### Using `GetAuthoritativeActivityResult`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, getAuthoritativeActivityResult, GetAuthoritativeActivityResultVariables } from '@money-rank/dataconnect';

// The `GetAuthoritativeActivityResult` query requires an argument of type `GetAuthoritativeActivityResultVariables`:
const getAuthoritativeActivityResultVars: GetAuthoritativeActivityResultVariables = {
  sessionId: ..., 
};

// Call the `getAuthoritativeActivityResult()` function to execute the query.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await getAuthoritativeActivityResult(getAuthoritativeActivityResultVars);
// Variables can be defined inline as well.
const { data } = await getAuthoritativeActivityResult({ sessionId: ..., });

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await getAuthoritativeActivityResult(dataConnect, getAuthoritativeActivityResultVars);

console.log(data.activityAttempts);

// Or, you can use the `Promise` API.
getAuthoritativeActivityResult(getAuthoritativeActivityResultVars).then((response) => {
  const data = response.data;
  console.log(data.activityAttempts);
});
```

### Using `GetAuthoritativeActivityResult`'s `QueryRef` function

```typescript
import { getDataConnect, executeQuery } from 'firebase/data-connect';
import { connectorConfig, getAuthoritativeActivityResultRef, GetAuthoritativeActivityResultVariables } from '@money-rank/dataconnect';

// The `GetAuthoritativeActivityResult` query requires an argument of type `GetAuthoritativeActivityResultVariables`:
const getAuthoritativeActivityResultVars: GetAuthoritativeActivityResultVariables = {
  sessionId: ..., 
};

// Call the `getAuthoritativeActivityResultRef()` function to get a reference to the query.
const ref = getAuthoritativeActivityResultRef(getAuthoritativeActivityResultVars);
// Variables can be defined inline as well.
const ref = getAuthoritativeActivityResultRef({ sessionId: ..., });

// You can also pass in a `DataConnect` instance to the `QueryRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = getAuthoritativeActivityResultRef(dataConnect, getAuthoritativeActivityResultVars);

// Call `executeQuery()` on the reference to execute the query.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeQuery(ref);

console.log(data.activityAttempts);

// Or, you can use the `Promise` API.
executeQuery(ref).then((response) => {
  const data = response.data;
  console.log(data.activityAttempts);
});
```

## ListMyActivityAttempts
You can execute the `ListMyActivityAttempts` query using the following action shortcut function, or by calling `executeQuery()` after calling the following `QueryRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
listMyActivityAttempts(vars: ListMyActivityAttemptsVariables, options?: ExecuteQueryOptions): QueryPromise<ListMyActivityAttemptsData, ListMyActivityAttemptsVariables>;

interface ListMyActivityAttemptsRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (vars: ListMyActivityAttemptsVariables): QueryRef<ListMyActivityAttemptsData, ListMyActivityAttemptsVariables>;
}
export const listMyActivityAttemptsRef: ListMyActivityAttemptsRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `QueryRef` function.
```typescript
listMyActivityAttempts(dc: DataConnect, vars: ListMyActivityAttemptsVariables, options?: ExecuteQueryOptions): QueryPromise<ListMyActivityAttemptsData, ListMyActivityAttemptsVariables>;

interface ListMyActivityAttemptsRef {
  ...
  (dc: DataConnect, vars: ListMyActivityAttemptsVariables): QueryRef<ListMyActivityAttemptsData, ListMyActivityAttemptsVariables>;
}
export const listMyActivityAttemptsRef: ListMyActivityAttemptsRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the listMyActivityAttemptsRef:
```typescript
const name = listMyActivityAttemptsRef.operationName;
console.log(name);
```

### Variables
The `ListMyActivityAttempts` query requires an argument of type `ListMyActivityAttemptsVariables`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:

```typescript
export interface ListMyActivityAttemptsVariables {
  phaseNumber: number;
  offset?: number | null;
}
```
### Return Type
Recall that executing the `ListMyActivityAttempts` query returns a `QueryPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `ListMyActivityAttemptsData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface ListMyActivityAttemptsData {
  activityAttempts: ({
    id: UUIDString;
    activityId: string;
    phaseNumber: number;
    score: number;
    correctAnswers: number;
    wrongAnswers: number;
    passed: boolean;
    firstCompletion: boolean;
    rewardBase: number;
    streakMultiplierPercent: number;
    streakBonus: number;
    rewardAmount: number;
    rewardLimitReached: boolean;
    rewardSuppressionReason: RewardSuppressionReason;
    createdAt: TimestampString;
  } & ActivityAttempt_Key)[];
}
```
### Using `ListMyActivityAttempts`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, listMyActivityAttempts, ListMyActivityAttemptsVariables } from '@money-rank/dataconnect';

// The `ListMyActivityAttempts` query requires an argument of type `ListMyActivityAttemptsVariables`:
const listMyActivityAttemptsVars: ListMyActivityAttemptsVariables = {
  phaseNumber: ..., 
  offset: ..., // optional
};

// Call the `listMyActivityAttempts()` function to execute the query.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await listMyActivityAttempts(listMyActivityAttemptsVars);
// Variables can be defined inline as well.
const { data } = await listMyActivityAttempts({ phaseNumber: ..., offset: ..., });

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await listMyActivityAttempts(dataConnect, listMyActivityAttemptsVars);

console.log(data.activityAttempts);

// Or, you can use the `Promise` API.
listMyActivityAttempts(listMyActivityAttemptsVars).then((response) => {
  const data = response.data;
  console.log(data.activityAttempts);
});
```

### Using `ListMyActivityAttempts`'s `QueryRef` function

```typescript
import { getDataConnect, executeQuery } from 'firebase/data-connect';
import { connectorConfig, listMyActivityAttemptsRef, ListMyActivityAttemptsVariables } from '@money-rank/dataconnect';

// The `ListMyActivityAttempts` query requires an argument of type `ListMyActivityAttemptsVariables`:
const listMyActivityAttemptsVars: ListMyActivityAttemptsVariables = {
  phaseNumber: ..., 
  offset: ..., // optional
};

// Call the `listMyActivityAttemptsRef()` function to get a reference to the query.
const ref = listMyActivityAttemptsRef(listMyActivityAttemptsVars);
// Variables can be defined inline as well.
const ref = listMyActivityAttemptsRef({ phaseNumber: ..., offset: ..., });

// You can also pass in a `DataConnect` instance to the `QueryRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = listMyActivityAttemptsRef(dataConnect, listMyActivityAttemptsVars);

// Call `executeQuery()` on the reference to execute the query.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeQuery(ref);

console.log(data.activityAttempts);

// Or, you can use the `Promise` API.
executeQuery(ref).then((response) => {
  const data = response.data;
  console.log(data.activityAttempts);
});
```

## GetEconomyConfig
You can execute the `GetEconomyConfig` query using the following action shortcut function, or by calling `executeQuery()` after calling the following `QueryRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
getEconomyConfig(options?: ExecuteQueryOptions): QueryPromise<GetEconomyConfigData, undefined>;

interface GetEconomyConfigRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (): QueryRef<GetEconomyConfigData, undefined>;
}
export const getEconomyConfigRef: GetEconomyConfigRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `QueryRef` function.
```typescript
getEconomyConfig(dc: DataConnect, options?: ExecuteQueryOptions): QueryPromise<GetEconomyConfigData, undefined>;

interface GetEconomyConfigRef {
  ...
  (dc: DataConnect): QueryRef<GetEconomyConfigData, undefined>;
}
export const getEconomyConfigRef: GetEconomyConfigRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the getEconomyConfigRef:
```typescript
const name = getEconomyConfigRef.operationName;
console.log(name);
```

### Variables
The `GetEconomyConfig` query has no variables.
### Return Type
Recall that executing the `GetEconomyConfig` query returns a `QueryPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `GetEconomyConfigData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface GetEconomyConfigData {
  economyConfig?: {
    configKey: string;
    firstContentReward: number;
    firstActivityReward: number;
    repeatActivityReward: number;
    rewardedRepeatLimitPerDay?: number | null;
    minimumRewardedAttemptIntervalSeconds: number;
    streakTier3Percent: number;
    streakTier5Percent: number;
    streakTier7Percent: number;
    updatedAt: TimestampString;
  } & EconomyConfig_Key;
}
```
### Using `GetEconomyConfig`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, getEconomyConfig } from '@money-rank/dataconnect';


// Call the `getEconomyConfig()` function to execute the query.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await getEconomyConfig();

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await getEconomyConfig(dataConnect);

console.log(data.economyConfig);

// Or, you can use the `Promise` API.
getEconomyConfig().then((response) => {
  const data = response.data;
  console.log(data.economyConfig);
});
```

### Using `GetEconomyConfig`'s `QueryRef` function

```typescript
import { getDataConnect, executeQuery } from 'firebase/data-connect';
import { connectorConfig, getEconomyConfigRef } from '@money-rank/dataconnect';


// Call the `getEconomyConfigRef()` function to get a reference to the query.
const ref = getEconomyConfigRef();

// You can also pass in a `DataConnect` instance to the `QueryRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = getEconomyConfigRef(dataConnect);

// Call `executeQuery()` on the reference to execute the query.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeQuery(ref);

console.log(data.economyConfig);

// Or, you can use the `Promise` API.
executeQuery(ref).then((response) => {
  const data = response.data;
  console.log(data.economyConfig);
});
```

## ListVisibleCompetitionPeriods
You can execute the `ListVisibleCompetitionPeriods` query using the following action shortcut function, or by calling `executeQuery()` after calling the following `QueryRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
listVisibleCompetitionPeriods(options?: ExecuteQueryOptions): QueryPromise<ListVisibleCompetitionPeriodsData, undefined>;

interface ListVisibleCompetitionPeriodsRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (): QueryRef<ListVisibleCompetitionPeriodsData, undefined>;
}
export const listVisibleCompetitionPeriodsRef: ListVisibleCompetitionPeriodsRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `QueryRef` function.
```typescript
listVisibleCompetitionPeriods(dc: DataConnect, options?: ExecuteQueryOptions): QueryPromise<ListVisibleCompetitionPeriodsData, undefined>;

interface ListVisibleCompetitionPeriodsRef {
  ...
  (dc: DataConnect): QueryRef<ListVisibleCompetitionPeriodsData, undefined>;
}
export const listVisibleCompetitionPeriodsRef: ListVisibleCompetitionPeriodsRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the listVisibleCompetitionPeriodsRef:
```typescript
const name = listVisibleCompetitionPeriodsRef.operationName;
console.log(name);
```

### Variables
The `ListVisibleCompetitionPeriods` query has no variables.
### Return Type
Recall that executing the `ListVisibleCompetitionPeriods` query returns a `QueryPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `ListVisibleCompetitionPeriodsData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface ListVisibleCompetitionPeriodsData {
  competitionPeriods: ({
    id: UUIDString;
    name: string;
    periodKey?: string | null;
    timeZone: string;
    schedule?: unknown | null;
    status: CompetitionPeriodStatus;
    startsAt: TimestampString;
    endsAt: TimestampString;
    pausedAt?: TimestampString | null;
    closedAt?: TimestampString | null;
    updatedAt: TimestampString;
  } & CompetitionPeriod_Key)[];
}
```
### Using `ListVisibleCompetitionPeriods`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, listVisibleCompetitionPeriods } from '@money-rank/dataconnect';


// Call the `listVisibleCompetitionPeriods()` function to execute the query.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await listVisibleCompetitionPeriods();

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await listVisibleCompetitionPeriods(dataConnect);

console.log(data.competitionPeriods);

// Or, you can use the `Promise` API.
listVisibleCompetitionPeriods().then((response) => {
  const data = response.data;
  console.log(data.competitionPeriods);
});
```

### Using `ListVisibleCompetitionPeriods`'s `QueryRef` function

```typescript
import { getDataConnect, executeQuery } from 'firebase/data-connect';
import { connectorConfig, listVisibleCompetitionPeriodsRef } from '@money-rank/dataconnect';


// Call the `listVisibleCompetitionPeriodsRef()` function to get a reference to the query.
const ref = listVisibleCompetitionPeriodsRef();

// You can also pass in a `DataConnect` instance to the `QueryRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = listVisibleCompetitionPeriodsRef(dataConnect);

// Call `executeQuery()` on the reference to execute the query.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeQuery(ref);

console.log(data.competitionPeriods);

// Or, you can use the `Promise` API.
executeQuery(ref).then((response) => {
  const data = response.data;
  console.log(data.competitionPeriods);
});
```

## GetCompetitionRankings
You can execute the `GetCompetitionRankings` query using the following action shortcut function, or by calling `executeQuery()` after calling the following `QueryRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
getCompetitionRankings(vars: GetCompetitionRankingsVariables, options?: ExecuteQueryOptions): QueryPromise<GetCompetitionRankingsData, GetCompetitionRankingsVariables>;

interface GetCompetitionRankingsRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (vars: GetCompetitionRankingsVariables): QueryRef<GetCompetitionRankingsData, GetCompetitionRankingsVariables>;
}
export const getCompetitionRankingsRef: GetCompetitionRankingsRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `QueryRef` function.
```typescript
getCompetitionRankings(dc: DataConnect, vars: GetCompetitionRankingsVariables, options?: ExecuteQueryOptions): QueryPromise<GetCompetitionRankingsData, GetCompetitionRankingsVariables>;

interface GetCompetitionRankingsRef {
  ...
  (dc: DataConnect, vars: GetCompetitionRankingsVariables): QueryRef<GetCompetitionRankingsData, GetCompetitionRankingsVariables>;
}
export const getCompetitionRankingsRef: GetCompetitionRankingsRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the getCompetitionRankingsRef:
```typescript
const name = getCompetitionRankingsRef.operationName;
console.log(name);
```

### Variables
The `GetCompetitionRankings` query requires an argument of type `GetCompetitionRankingsVariables`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:

```typescript
export interface GetCompetitionRankingsVariables {
  periodId: UUIDString;
  studentLimit?: number | null;
}
```
### Return Type
Recall that executing the `GetCompetitionRankings` query returns a `QueryPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `GetCompetitionRankingsData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface GetCompetitionRankingsData {
  individualRanking?: unknown[] | null;
  classRanking?: unknown[] | null;
}
```
### Using `GetCompetitionRankings`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, getCompetitionRankings, GetCompetitionRankingsVariables } from '@money-rank/dataconnect';

// The `GetCompetitionRankings` query requires an argument of type `GetCompetitionRankingsVariables`:
const getCompetitionRankingsVars: GetCompetitionRankingsVariables = {
  periodId: ..., 
  studentLimit: ..., // optional
};

// Call the `getCompetitionRankings()` function to execute the query.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await getCompetitionRankings(getCompetitionRankingsVars);
// Variables can be defined inline as well.
const { data } = await getCompetitionRankings({ periodId: ..., studentLimit: ..., });

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await getCompetitionRankings(dataConnect, getCompetitionRankingsVars);

console.log(data.individualRanking);
console.log(data.classRanking);

// Or, you can use the `Promise` API.
getCompetitionRankings(getCompetitionRankingsVars).then((response) => {
  const data = response.data;
  console.log(data.individualRanking);
  console.log(data.classRanking);
});
```

### Using `GetCompetitionRankings`'s `QueryRef` function

```typescript
import { getDataConnect, executeQuery } from 'firebase/data-connect';
import { connectorConfig, getCompetitionRankingsRef, GetCompetitionRankingsVariables } from '@money-rank/dataconnect';

// The `GetCompetitionRankings` query requires an argument of type `GetCompetitionRankingsVariables`:
const getCompetitionRankingsVars: GetCompetitionRankingsVariables = {
  periodId: ..., 
  studentLimit: ..., // optional
};

// Call the `getCompetitionRankingsRef()` function to get a reference to the query.
const ref = getCompetitionRankingsRef(getCompetitionRankingsVars);
// Variables can be defined inline as well.
const ref = getCompetitionRankingsRef({ periodId: ..., studentLimit: ..., });

// You can also pass in a `DataConnect` instance to the `QueryRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = getCompetitionRankingsRef(dataConnect, getCompetitionRankingsVars);

// Call `executeQuery()` on the reference to execute the query.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeQuery(ref);

console.log(data.individualRanking);
console.log(data.classRanking);

// Or, you can use the `Promise` API.
executeQuery(ref).then((response) => {
  const data = response.data;
  console.log(data.individualRanking);
  console.log(data.classRanking);
});
```

## GetGlobalRankings
You can execute the `GetGlobalRankings` query using the following action shortcut function, or by calling `executeQuery()` after calling the following `QueryRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
getGlobalRankings(vars?: GetGlobalRankingsVariables, options?: ExecuteQueryOptions): QueryPromise<GetGlobalRankingsData, GetGlobalRankingsVariables>;

interface GetGlobalRankingsRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (vars?: GetGlobalRankingsVariables): QueryRef<GetGlobalRankingsData, GetGlobalRankingsVariables>;
}
export const getGlobalRankingsRef: GetGlobalRankingsRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `QueryRef` function.
```typescript
getGlobalRankings(dc: DataConnect, vars?: GetGlobalRankingsVariables, options?: ExecuteQueryOptions): QueryPromise<GetGlobalRankingsData, GetGlobalRankingsVariables>;

interface GetGlobalRankingsRef {
  ...
  (dc: DataConnect, vars?: GetGlobalRankingsVariables): QueryRef<GetGlobalRankingsData, GetGlobalRankingsVariables>;
}
export const getGlobalRankingsRef: GetGlobalRankingsRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the getGlobalRankingsRef:
```typescript
const name = getGlobalRankingsRef.operationName;
console.log(name);
```

### Variables
The `GetGlobalRankings` query has an optional argument of type `GetGlobalRankingsVariables`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:

```typescript
export interface GetGlobalRankingsVariables {
  studentLimit?: number | null;
}
```
### Return Type
Recall that executing the `GetGlobalRankings` query returns a `QueryPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `GetGlobalRankingsData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface GetGlobalRankingsData {
  individualRanking?: unknown[] | null;
  classRanking?: unknown[] | null;
}
```
### Using `GetGlobalRankings`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, getGlobalRankings, GetGlobalRankingsVariables } from '@money-rank/dataconnect';

// The `GetGlobalRankings` query has an optional argument of type `GetGlobalRankingsVariables`:
const getGlobalRankingsVars: GetGlobalRankingsVariables = {
  studentLimit: ..., // optional
};

// Call the `getGlobalRankings()` function to execute the query.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await getGlobalRankings(getGlobalRankingsVars);
// Variables can be defined inline as well.
const { data } = await getGlobalRankings({ studentLimit: ..., });
// Since all variables are optional for this query, you can omit the `GetGlobalRankingsVariables` argument.
const { data } = await getGlobalRankings();

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await getGlobalRankings(dataConnect, getGlobalRankingsVars);

console.log(data.individualRanking);
console.log(data.classRanking);

// Or, you can use the `Promise` API.
getGlobalRankings(getGlobalRankingsVars).then((response) => {
  const data = response.data;
  console.log(data.individualRanking);
  console.log(data.classRanking);
});
```

### Using `GetGlobalRankings`'s `QueryRef` function

```typescript
import { getDataConnect, executeQuery } from 'firebase/data-connect';
import { connectorConfig, getGlobalRankingsRef, GetGlobalRankingsVariables } from '@money-rank/dataconnect';

// The `GetGlobalRankings` query has an optional argument of type `GetGlobalRankingsVariables`:
const getGlobalRankingsVars: GetGlobalRankingsVariables = {
  studentLimit: ..., // optional
};

// Call the `getGlobalRankingsRef()` function to get a reference to the query.
const ref = getGlobalRankingsRef(getGlobalRankingsVars);
// Variables can be defined inline as well.
const ref = getGlobalRankingsRef({ studentLimit: ..., });
// Since all variables are optional for this query, you can omit the `GetGlobalRankingsVariables` argument.
const ref = getGlobalRankingsRef();

// You can also pass in a `DataConnect` instance to the `QueryRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = getGlobalRankingsRef(dataConnect, getGlobalRankingsVars);

// Call `executeQuery()` on the reference to execute the query.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeQuery(ref);

console.log(data.individualRanking);
console.log(data.classRanking);

// Or, you can use the `Promise` API.
executeQuery(ref).then((response) => {
  const data = response.data;
  console.log(data.individualRanking);
  console.log(data.classRanking);
});
```

## GetCompetitionAbuseSignals
You can execute the `GetCompetitionAbuseSignals` query using the following action shortcut function, or by calling `executeQuery()` after calling the following `QueryRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
getCompetitionAbuseSignals(vars: GetCompetitionAbuseSignalsVariables, options?: ExecuteQueryOptions): QueryPromise<GetCompetitionAbuseSignalsData, GetCompetitionAbuseSignalsVariables>;

interface GetCompetitionAbuseSignalsRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (vars: GetCompetitionAbuseSignalsVariables): QueryRef<GetCompetitionAbuseSignalsData, GetCompetitionAbuseSignalsVariables>;
}
export const getCompetitionAbuseSignalsRef: GetCompetitionAbuseSignalsRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `QueryRef` function.
```typescript
getCompetitionAbuseSignals(dc: DataConnect, vars: GetCompetitionAbuseSignalsVariables, options?: ExecuteQueryOptions): QueryPromise<GetCompetitionAbuseSignalsData, GetCompetitionAbuseSignalsVariables>;

interface GetCompetitionAbuseSignalsRef {
  ...
  (dc: DataConnect, vars: GetCompetitionAbuseSignalsVariables): QueryRef<GetCompetitionAbuseSignalsData, GetCompetitionAbuseSignalsVariables>;
}
export const getCompetitionAbuseSignalsRef: GetCompetitionAbuseSignalsRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the getCompetitionAbuseSignalsRef:
```typescript
const name = getCompetitionAbuseSignalsRef.operationName;
console.log(name);
```

### Variables
The `GetCompetitionAbuseSignals` query requires an argument of type `GetCompetitionAbuseSignalsVariables`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:

```typescript
export interface GetCompetitionAbuseSignalsVariables {
  periodId: UUIDString;
  minimumApprovedAttempts?: number | null;
}
```
### Return Type
Recall that executing the `GetCompetitionAbuseSignals` query returns a `QueryPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `GetCompetitionAbuseSignalsData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface GetCompetitionAbuseSignalsData {
  signals?: unknown[] | null;
}
```
### Using `GetCompetitionAbuseSignals`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, getCompetitionAbuseSignals, GetCompetitionAbuseSignalsVariables } from '@money-rank/dataconnect';

// The `GetCompetitionAbuseSignals` query requires an argument of type `GetCompetitionAbuseSignalsVariables`:
const getCompetitionAbuseSignalsVars: GetCompetitionAbuseSignalsVariables = {
  periodId: ..., 
  minimumApprovedAttempts: ..., // optional
};

// Call the `getCompetitionAbuseSignals()` function to execute the query.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await getCompetitionAbuseSignals(getCompetitionAbuseSignalsVars);
// Variables can be defined inline as well.
const { data } = await getCompetitionAbuseSignals({ periodId: ..., minimumApprovedAttempts: ..., });

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await getCompetitionAbuseSignals(dataConnect, getCompetitionAbuseSignalsVars);

console.log(data.signals);

// Or, you can use the `Promise` API.
getCompetitionAbuseSignals(getCompetitionAbuseSignalsVars).then((response) => {
  const data = response.data;
  console.log(data.signals);
});
```

### Using `GetCompetitionAbuseSignals`'s `QueryRef` function

```typescript
import { getDataConnect, executeQuery } from 'firebase/data-connect';
import { connectorConfig, getCompetitionAbuseSignalsRef, GetCompetitionAbuseSignalsVariables } from '@money-rank/dataconnect';

// The `GetCompetitionAbuseSignals` query requires an argument of type `GetCompetitionAbuseSignalsVariables`:
const getCompetitionAbuseSignalsVars: GetCompetitionAbuseSignalsVariables = {
  periodId: ..., 
  minimumApprovedAttempts: ..., // optional
};

// Call the `getCompetitionAbuseSignalsRef()` function to get a reference to the query.
const ref = getCompetitionAbuseSignalsRef(getCompetitionAbuseSignalsVars);
// Variables can be defined inline as well.
const ref = getCompetitionAbuseSignalsRef({ periodId: ..., minimumApprovedAttempts: ..., });

// You can also pass in a `DataConnect` instance to the `QueryRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = getCompetitionAbuseSignalsRef(dataConnect, getCompetitionAbuseSignalsVars);

// Call `executeQuery()` on the reference to execute the query.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeQuery(ref);

console.log(data.signals);

// Or, you can use the `Promise` API.
executeQuery(ref).then((response) => {
  const data = response.data;
  console.log(data.signals);
});
```

## ListTeacherCompetitionPeriods
You can execute the `ListTeacherCompetitionPeriods` query using the following action shortcut function, or by calling `executeQuery()` after calling the following `QueryRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
listTeacherCompetitionPeriods(vars?: ListTeacherCompetitionPeriodsVariables, options?: ExecuteQueryOptions): QueryPromise<ListTeacherCompetitionPeriodsData, ListTeacherCompetitionPeriodsVariables>;

interface ListTeacherCompetitionPeriodsRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (vars?: ListTeacherCompetitionPeriodsVariables): QueryRef<ListTeacherCompetitionPeriodsData, ListTeacherCompetitionPeriodsVariables>;
}
export const listTeacherCompetitionPeriodsRef: ListTeacherCompetitionPeriodsRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `QueryRef` function.
```typescript
listTeacherCompetitionPeriods(dc: DataConnect, vars?: ListTeacherCompetitionPeriodsVariables, options?: ExecuteQueryOptions): QueryPromise<ListTeacherCompetitionPeriodsData, ListTeacherCompetitionPeriodsVariables>;

interface ListTeacherCompetitionPeriodsRef {
  ...
  (dc: DataConnect, vars?: ListTeacherCompetitionPeriodsVariables): QueryRef<ListTeacherCompetitionPeriodsData, ListTeacherCompetitionPeriodsVariables>;
}
export const listTeacherCompetitionPeriodsRef: ListTeacherCompetitionPeriodsRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the listTeacherCompetitionPeriodsRef:
```typescript
const name = listTeacherCompetitionPeriodsRef.operationName;
console.log(name);
```

### Variables
The `ListTeacherCompetitionPeriods` query has an optional argument of type `ListTeacherCompetitionPeriodsVariables`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:

```typescript
export interface ListTeacherCompetitionPeriodsVariables {
  limit?: number | null;
}
```
### Return Type
Recall that executing the `ListTeacherCompetitionPeriods` query returns a `QueryPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `ListTeacherCompetitionPeriodsData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface ListTeacherCompetitionPeriodsData {
  periods?: unknown[] | null;
}
```
### Using `ListTeacherCompetitionPeriods`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, listTeacherCompetitionPeriods, ListTeacherCompetitionPeriodsVariables } from '@money-rank/dataconnect';

// The `ListTeacherCompetitionPeriods` query has an optional argument of type `ListTeacherCompetitionPeriodsVariables`:
const listTeacherCompetitionPeriodsVars: ListTeacherCompetitionPeriodsVariables = {
  limit: ..., // optional
};

// Call the `listTeacherCompetitionPeriods()` function to execute the query.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await listTeacherCompetitionPeriods(listTeacherCompetitionPeriodsVars);
// Variables can be defined inline as well.
const { data } = await listTeacherCompetitionPeriods({ limit: ..., });
// Since all variables are optional for this query, you can omit the `ListTeacherCompetitionPeriodsVariables` argument.
const { data } = await listTeacherCompetitionPeriods();

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await listTeacherCompetitionPeriods(dataConnect, listTeacherCompetitionPeriodsVars);

console.log(data.periods);

// Or, you can use the `Promise` API.
listTeacherCompetitionPeriods(listTeacherCompetitionPeriodsVars).then((response) => {
  const data = response.data;
  console.log(data.periods);
});
```

### Using `ListTeacherCompetitionPeriods`'s `QueryRef` function

```typescript
import { getDataConnect, executeQuery } from 'firebase/data-connect';
import { connectorConfig, listTeacherCompetitionPeriodsRef, ListTeacherCompetitionPeriodsVariables } from '@money-rank/dataconnect';

// The `ListTeacherCompetitionPeriods` query has an optional argument of type `ListTeacherCompetitionPeriodsVariables`:
const listTeacherCompetitionPeriodsVars: ListTeacherCompetitionPeriodsVariables = {
  limit: ..., // optional
};

// Call the `listTeacherCompetitionPeriodsRef()` function to get a reference to the query.
const ref = listTeacherCompetitionPeriodsRef(listTeacherCompetitionPeriodsVars);
// Variables can be defined inline as well.
const ref = listTeacherCompetitionPeriodsRef({ limit: ..., });
// Since all variables are optional for this query, you can omit the `ListTeacherCompetitionPeriodsVariables` argument.
const ref = listTeacherCompetitionPeriodsRef();

// You can also pass in a `DataConnect` instance to the `QueryRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = listTeacherCompetitionPeriodsRef(dataConnect, listTeacherCompetitionPeriodsVars);

// Call `executeQuery()` on the reference to execute the query.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeQuery(ref);

console.log(data.periods);

// Or, you can use the `Promise` API.
executeQuery(ref).then((response) => {
  const data = response.data;
  console.log(data.periods);
});
```

## GetTeacherDashboard
You can execute the `GetTeacherDashboard` query using the following action shortcut function, or by calling `executeQuery()` after calling the following `QueryRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
getTeacherDashboard(vars: GetTeacherDashboardVariables, options?: ExecuteQueryOptions): QueryPromise<GetTeacherDashboardData, GetTeacherDashboardVariables>;

interface GetTeacherDashboardRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (vars: GetTeacherDashboardVariables): QueryRef<GetTeacherDashboardData, GetTeacherDashboardVariables>;
}
export const getTeacherDashboardRef: GetTeacherDashboardRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `QueryRef` function.
```typescript
getTeacherDashboard(dc: DataConnect, vars: GetTeacherDashboardVariables, options?: ExecuteQueryOptions): QueryPromise<GetTeacherDashboardData, GetTeacherDashboardVariables>;

interface GetTeacherDashboardRef {
  ...
  (dc: DataConnect, vars: GetTeacherDashboardVariables): QueryRef<GetTeacherDashboardData, GetTeacherDashboardVariables>;
}
export const getTeacherDashboardRef: GetTeacherDashboardRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the getTeacherDashboardRef:
```typescript
const name = getTeacherDashboardRef.operationName;
console.log(name);
```

### Variables
The `GetTeacherDashboard` query requires an argument of type `GetTeacherDashboardVariables`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:

```typescript
export interface GetTeacherDashboardVariables {
  periodId: UUIDString;
  studentLimit?: number | null;
}
```
### Return Type
Recall that executing the `GetTeacherDashboard` query returns a `QueryPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `GetTeacherDashboardData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface GetTeacherDashboardData {
  summary?: unknown | null;
  classMetrics?: unknown[] | null;
  phaseMetrics?: unknown[] | null;
  studentMetrics?: unknown[] | null;
}
```
### Using `GetTeacherDashboard`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, getTeacherDashboard, GetTeacherDashboardVariables } from '@money-rank/dataconnect';

// The `GetTeacherDashboard` query requires an argument of type `GetTeacherDashboardVariables`:
const getTeacherDashboardVars: GetTeacherDashboardVariables = {
  periodId: ..., 
  studentLimit: ..., // optional
};

// Call the `getTeacherDashboard()` function to execute the query.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await getTeacherDashboard(getTeacherDashboardVars);
// Variables can be defined inline as well.
const { data } = await getTeacherDashboard({ periodId: ..., studentLimit: ..., });

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await getTeacherDashboard(dataConnect, getTeacherDashboardVars);

console.log(data.summary);
console.log(data.classMetrics);
console.log(data.phaseMetrics);
console.log(data.studentMetrics);

// Or, you can use the `Promise` API.
getTeacherDashboard(getTeacherDashboardVars).then((response) => {
  const data = response.data;
  console.log(data.summary);
  console.log(data.classMetrics);
  console.log(data.phaseMetrics);
  console.log(data.studentMetrics);
});
```

### Using `GetTeacherDashboard`'s `QueryRef` function

```typescript
import { getDataConnect, executeQuery } from 'firebase/data-connect';
import { connectorConfig, getTeacherDashboardRef, GetTeacherDashboardVariables } from '@money-rank/dataconnect';

// The `GetTeacherDashboard` query requires an argument of type `GetTeacherDashboardVariables`:
const getTeacherDashboardVars: GetTeacherDashboardVariables = {
  periodId: ..., 
  studentLimit: ..., // optional
};

// Call the `getTeacherDashboardRef()` function to get a reference to the query.
const ref = getTeacherDashboardRef(getTeacherDashboardVars);
// Variables can be defined inline as well.
const ref = getTeacherDashboardRef({ periodId: ..., studentLimit: ..., });

// You can also pass in a `DataConnect` instance to the `QueryRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = getTeacherDashboardRef(dataConnect, getTeacherDashboardVars);

// Call `executeQuery()` on the reference to execute the query.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeQuery(ref);

console.log(data.summary);
console.log(data.classMetrics);
console.log(data.phaseMetrics);
console.log(data.studentMetrics);

// Or, you can use the `Promise` API.
executeQuery(ref).then((response) => {
  const data = response.data;
  console.log(data.summary);
  console.log(data.classMetrics);
  console.log(data.phaseMetrics);
  console.log(data.studentMetrics);
});
```

## GetPedagogicalBankStatus
You can execute the `GetPedagogicalBankStatus` query using the following action shortcut function, or by calling `executeQuery()` after calling the following `QueryRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
getPedagogicalBankStatus(options?: ExecuteQueryOptions): QueryPromise<GetPedagogicalBankStatusData, undefined>;

interface GetPedagogicalBankStatusRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (): QueryRef<GetPedagogicalBankStatusData, undefined>;
}
export const getPedagogicalBankStatusRef: GetPedagogicalBankStatusRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `QueryRef` function.
```typescript
getPedagogicalBankStatus(dc: DataConnect, options?: ExecuteQueryOptions): QueryPromise<GetPedagogicalBankStatusData, undefined>;

interface GetPedagogicalBankStatusRef {
  ...
  (dc: DataConnect): QueryRef<GetPedagogicalBankStatusData, undefined>;
}
export const getPedagogicalBankStatusRef: GetPedagogicalBankStatusRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the getPedagogicalBankStatusRef:
```typescript
const name = getPedagogicalBankStatusRef.operationName;
console.log(name);
```

### Variables
The `GetPedagogicalBankStatus` query has no variables.
### Return Type
Recall that executing the `GetPedagogicalBankStatus` query returns a `QueryPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `GetPedagogicalBankStatusData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface GetPedagogicalBankStatusData {
  latestLoad?: unknown | null;
  counts?: unknown[] | null;
  items?: unknown[] | null;
}
```
### Using `GetPedagogicalBankStatus`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, getPedagogicalBankStatus } from '@money-rank/dataconnect';


// Call the `getPedagogicalBankStatus()` function to execute the query.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await getPedagogicalBankStatus();

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await getPedagogicalBankStatus(dataConnect);

console.log(data.latestLoad);
console.log(data.counts);
console.log(data.items);

// Or, you can use the `Promise` API.
getPedagogicalBankStatus().then((response) => {
  const data = response.data;
  console.log(data.latestLoad);
  console.log(data.counts);
  console.log(data.items);
});
```

### Using `GetPedagogicalBankStatus`'s `QueryRef` function

```typescript
import { getDataConnect, executeQuery } from 'firebase/data-connect';
import { connectorConfig, getPedagogicalBankStatusRef } from '@money-rank/dataconnect';


// Call the `getPedagogicalBankStatusRef()` function to get a reference to the query.
const ref = getPedagogicalBankStatusRef();

// You can also pass in a `DataConnect` instance to the `QueryRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = getPedagogicalBankStatusRef(dataConnect);

// Call `executeQuery()` on the reference to execute the query.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeQuery(ref);

console.log(data.latestLoad);
console.log(data.counts);
console.log(data.items);

// Or, you can use the `Promise` API.
executeQuery(ref).then((response) => {
  const data = response.data;
  console.log(data.latestLoad);
  console.log(data.counts);
  console.log(data.items);
});
```

## ListActivePedagogicalItemsForActivity
You can execute the `ListActivePedagogicalItemsForActivity` query using the following action shortcut function, or by calling `executeQuery()` after calling the following `QueryRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
listActivePedagogicalItemsForActivity(vars: ListActivePedagogicalItemsForActivityVariables, options?: ExecuteQueryOptions): QueryPromise<ListActivePedagogicalItemsForActivityData, ListActivePedagogicalItemsForActivityVariables>;

interface ListActivePedagogicalItemsForActivityRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (vars: ListActivePedagogicalItemsForActivityVariables): QueryRef<ListActivePedagogicalItemsForActivityData, ListActivePedagogicalItemsForActivityVariables>;
}
export const listActivePedagogicalItemsForActivityRef: ListActivePedagogicalItemsForActivityRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `QueryRef` function.
```typescript
listActivePedagogicalItemsForActivity(dc: DataConnect, vars: ListActivePedagogicalItemsForActivityVariables, options?: ExecuteQueryOptions): QueryPromise<ListActivePedagogicalItemsForActivityData, ListActivePedagogicalItemsForActivityVariables>;

interface ListActivePedagogicalItemsForActivityRef {
  ...
  (dc: DataConnect, vars: ListActivePedagogicalItemsForActivityVariables): QueryRef<ListActivePedagogicalItemsForActivityData, ListActivePedagogicalItemsForActivityVariables>;
}
export const listActivePedagogicalItemsForActivityRef: ListActivePedagogicalItemsForActivityRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the listActivePedagogicalItemsForActivityRef:
```typescript
const name = listActivePedagogicalItemsForActivityRef.operationName;
console.log(name);
```

### Variables
The `ListActivePedagogicalItemsForActivity` query requires an argument of type `ListActivePedagogicalItemsForActivityVariables`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:

```typescript
export interface ListActivePedagogicalItemsForActivityVariables {
  activityId: string;
}
```
### Return Type
Recall that executing the `ListActivePedagogicalItemsForActivity` query returns a `QueryPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `ListActivePedagogicalItemsForActivityData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface ListActivePedagogicalItemsForActivityData {
  pedagogicalItems: ({
    activityId: string;
    version: string;
    itemId: string;
    phaseNumber: number;
    itemType: PedagogicalItemType;
    characterId?: string | null;
    difficulty: PedagogicalDifficulty;
    stage?: number | null;
    pathCondition?: string | null;
    publicPayload: unknown;
    secretPayload: unknown;
    sourceId: string;
    sourceUrl: string;
    tags: string[];
    active: boolean;
    reviewStatus: PedagogicalReviewStatus;
    origin: string;
    contentHash: string;
    loadHash: string;
  } & PedagogicalItem_Key)[];
}
```
### Using `ListActivePedagogicalItemsForActivity`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, listActivePedagogicalItemsForActivity, ListActivePedagogicalItemsForActivityVariables } from '@money-rank/dataconnect';

// The `ListActivePedagogicalItemsForActivity` query requires an argument of type `ListActivePedagogicalItemsForActivityVariables`:
const listActivePedagogicalItemsForActivityVars: ListActivePedagogicalItemsForActivityVariables = {
  activityId: ..., 
};

// Call the `listActivePedagogicalItemsForActivity()` function to execute the query.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await listActivePedagogicalItemsForActivity(listActivePedagogicalItemsForActivityVars);
// Variables can be defined inline as well.
const { data } = await listActivePedagogicalItemsForActivity({ activityId: ..., });

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await listActivePedagogicalItemsForActivity(dataConnect, listActivePedagogicalItemsForActivityVars);

console.log(data.pedagogicalItems);

// Or, you can use the `Promise` API.
listActivePedagogicalItemsForActivity(listActivePedagogicalItemsForActivityVars).then((response) => {
  const data = response.data;
  console.log(data.pedagogicalItems);
});
```

### Using `ListActivePedagogicalItemsForActivity`'s `QueryRef` function

```typescript
import { getDataConnect, executeQuery } from 'firebase/data-connect';
import { connectorConfig, listActivePedagogicalItemsForActivityRef, ListActivePedagogicalItemsForActivityVariables } from '@money-rank/dataconnect';

// The `ListActivePedagogicalItemsForActivity` query requires an argument of type `ListActivePedagogicalItemsForActivityVariables`:
const listActivePedagogicalItemsForActivityVars: ListActivePedagogicalItemsForActivityVariables = {
  activityId: ..., 
};

// Call the `listActivePedagogicalItemsForActivityRef()` function to get a reference to the query.
const ref = listActivePedagogicalItemsForActivityRef(listActivePedagogicalItemsForActivityVars);
// Variables can be defined inline as well.
const ref = listActivePedagogicalItemsForActivityRef({ activityId: ..., });

// You can also pass in a `DataConnect` instance to the `QueryRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = listActivePedagogicalItemsForActivityRef(dataConnect, listActivePedagogicalItemsForActivityVars);

// Call `executeQuery()` on the reference to execute the query.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeQuery(ref);

console.log(data.pedagogicalItems);

// Or, you can use the `Promise` API.
executeQuery(ref).then((response) => {
  const data = response.data;
  console.log(data.pedagogicalItems);
});
```

## ListStudentSeenPedagogicalItemIds
You can execute the `ListStudentSeenPedagogicalItemIds` query using the following action shortcut function, or by calling `executeQuery()` after calling the following `QueryRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
listStudentSeenPedagogicalItemIds(vars: ListStudentSeenPedagogicalItemIdsVariables, options?: ExecuteQueryOptions): QueryPromise<ListStudentSeenPedagogicalItemIdsData, ListStudentSeenPedagogicalItemIdsVariables>;

interface ListStudentSeenPedagogicalItemIdsRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (vars: ListStudentSeenPedagogicalItemIdsVariables): QueryRef<ListStudentSeenPedagogicalItemIdsData, ListStudentSeenPedagogicalItemIdsVariables>;
}
export const listStudentSeenPedagogicalItemIdsRef: ListStudentSeenPedagogicalItemIdsRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `QueryRef` function.
```typescript
listStudentSeenPedagogicalItemIds(dc: DataConnect, vars: ListStudentSeenPedagogicalItemIdsVariables, options?: ExecuteQueryOptions): QueryPromise<ListStudentSeenPedagogicalItemIdsData, ListStudentSeenPedagogicalItemIdsVariables>;

interface ListStudentSeenPedagogicalItemIdsRef {
  ...
  (dc: DataConnect, vars: ListStudentSeenPedagogicalItemIdsVariables): QueryRef<ListStudentSeenPedagogicalItemIdsData, ListStudentSeenPedagogicalItemIdsVariables>;
}
export const listStudentSeenPedagogicalItemIdsRef: ListStudentSeenPedagogicalItemIdsRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the listStudentSeenPedagogicalItemIdsRef:
```typescript
const name = listStudentSeenPedagogicalItemIdsRef.operationName;
console.log(name);
```

### Variables
The `ListStudentSeenPedagogicalItemIds` query requires an argument of type `ListStudentSeenPedagogicalItemIdsVariables`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:

```typescript
export interface ListStudentSeenPedagogicalItemIdsVariables {
  studentUid: string;
  activityId: string;
}
```
### Return Type
Recall that executing the `ListStudentSeenPedagogicalItemIds` query returns a `QueryPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `ListStudentSeenPedagogicalItemIdsData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface ListStudentSeenPedagogicalItemIdsData {
  seenItems?: unknown[] | null;
}
```
### Using `ListStudentSeenPedagogicalItemIds`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, listStudentSeenPedagogicalItemIds, ListStudentSeenPedagogicalItemIdsVariables } from '@money-rank/dataconnect';

// The `ListStudentSeenPedagogicalItemIds` query requires an argument of type `ListStudentSeenPedagogicalItemIdsVariables`:
const listStudentSeenPedagogicalItemIdsVars: ListStudentSeenPedagogicalItemIdsVariables = {
  studentUid: ..., 
  activityId: ..., 
};

// Call the `listStudentSeenPedagogicalItemIds()` function to execute the query.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await listStudentSeenPedagogicalItemIds(listStudentSeenPedagogicalItemIdsVars);
// Variables can be defined inline as well.
const { data } = await listStudentSeenPedagogicalItemIds({ studentUid: ..., activityId: ..., });

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await listStudentSeenPedagogicalItemIds(dataConnect, listStudentSeenPedagogicalItemIdsVars);

console.log(data.seenItems);

// Or, you can use the `Promise` API.
listStudentSeenPedagogicalItemIds(listStudentSeenPedagogicalItemIdsVars).then((response) => {
  const data = response.data;
  console.log(data.seenItems);
});
```

### Using `ListStudentSeenPedagogicalItemIds`'s `QueryRef` function

```typescript
import { getDataConnect, executeQuery } from 'firebase/data-connect';
import { connectorConfig, listStudentSeenPedagogicalItemIdsRef, ListStudentSeenPedagogicalItemIdsVariables } from '@money-rank/dataconnect';

// The `ListStudentSeenPedagogicalItemIds` query requires an argument of type `ListStudentSeenPedagogicalItemIdsVariables`:
const listStudentSeenPedagogicalItemIdsVars: ListStudentSeenPedagogicalItemIdsVariables = {
  studentUid: ..., 
  activityId: ..., 
};

// Call the `listStudentSeenPedagogicalItemIdsRef()` function to get a reference to the query.
const ref = listStudentSeenPedagogicalItemIdsRef(listStudentSeenPedagogicalItemIdsVars);
// Variables can be defined inline as well.
const ref = listStudentSeenPedagogicalItemIdsRef({ studentUid: ..., activityId: ..., });

// You can also pass in a `DataConnect` instance to the `QueryRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = listStudentSeenPedagogicalItemIdsRef(dataConnect, listStudentSeenPedagogicalItemIdsVars);

// Call `executeQuery()` on the reference to execute the query.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeQuery(ref);

console.log(data.seenItems);

// Or, you can use the `Promise` API.
executeQuery(ref).then((response) => {
  const data = response.data;
  console.log(data.seenItems);
});
```

## GetPilotClassBinding
You can execute the `GetPilotClassBinding` query using the following action shortcut function, or by calling `executeQuery()` after calling the following `QueryRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
getPilotClassBinding(vars: GetPilotClassBindingVariables, options?: ExecuteQueryOptions): QueryPromise<GetPilotClassBindingData, GetPilotClassBindingVariables>;

interface GetPilotClassBindingRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (vars: GetPilotClassBindingVariables): QueryRef<GetPilotClassBindingData, GetPilotClassBindingVariables>;
}
export const getPilotClassBindingRef: GetPilotClassBindingRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `QueryRef` function.
```typescript
getPilotClassBinding(dc: DataConnect, vars: GetPilotClassBindingVariables, options?: ExecuteQueryOptions): QueryPromise<GetPilotClassBindingData, GetPilotClassBindingVariables>;

interface GetPilotClassBindingRef {
  ...
  (dc: DataConnect, vars: GetPilotClassBindingVariables): QueryRef<GetPilotClassBindingData, GetPilotClassBindingVariables>;
}
export const getPilotClassBindingRef: GetPilotClassBindingRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the getPilotClassBindingRef:
```typescript
const name = getPilotClassBindingRef.operationName;
console.log(name);
```

### Variables
The `GetPilotClassBinding` query requires an argument of type `GetPilotClassBindingVariables`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:

```typescript
export interface GetPilotClassBindingVariables {
  studentUid: string;
}
```
### Return Type
Recall that executing the `GetPilotClassBinding` query returns a `QueryPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `GetPilotClassBindingData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface GetPilotClassBindingData {
  user?: {
    uid: string;
    role: UserRole;
    classGroup?: StudentClass | null;
    profileCompleted: boolean;
    capiCoins: number;
    currentPhase: number;
    currentStreak: number;
  } & User_Key;
}
```
### Using `GetPilotClassBinding`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, getPilotClassBinding, GetPilotClassBindingVariables } from '@money-rank/dataconnect';

// The `GetPilotClassBinding` query requires an argument of type `GetPilotClassBindingVariables`:
const getPilotClassBindingVars: GetPilotClassBindingVariables = {
  studentUid: ..., 
};

// Call the `getPilotClassBinding()` function to execute the query.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await getPilotClassBinding(getPilotClassBindingVars);
// Variables can be defined inline as well.
const { data } = await getPilotClassBinding({ studentUid: ..., });

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await getPilotClassBinding(dataConnect, getPilotClassBindingVars);

console.log(data.user);

// Or, you can use the `Promise` API.
getPilotClassBinding(getPilotClassBindingVars).then((response) => {
  const data = response.data;
  console.log(data.user);
});
```

### Using `GetPilotClassBinding`'s `QueryRef` function

```typescript
import { getDataConnect, executeQuery } from 'firebase/data-connect';
import { connectorConfig, getPilotClassBindingRef, GetPilotClassBindingVariables } from '@money-rank/dataconnect';

// The `GetPilotClassBinding` query requires an argument of type `GetPilotClassBindingVariables`:
const getPilotClassBindingVars: GetPilotClassBindingVariables = {
  studentUid: ..., 
};

// Call the `getPilotClassBindingRef()` function to get a reference to the query.
const ref = getPilotClassBindingRef(getPilotClassBindingVars);
// Variables can be defined inline as well.
const ref = getPilotClassBindingRef({ studentUid: ..., });

// You can also pass in a `DataConnect` instance to the `QueryRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = getPilotClassBindingRef(dataConnect, getPilotClassBindingVars);

// Call `executeQuery()` on the reference to execute the query.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeQuery(ref);

console.log(data.user);

// Or, you can use the `Promise` API.
executeQuery(ref).then((response) => {
  const data = response.data;
  console.log(data.user);
});
```

## ResolveCompetitionPeriodByKey
You can execute the `ResolveCompetitionPeriodByKey` query using the following action shortcut function, or by calling `executeQuery()` after calling the following `QueryRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
resolveCompetitionPeriodByKey(vars: ResolveCompetitionPeriodByKeyVariables, options?: ExecuteQueryOptions): QueryPromise<ResolveCompetitionPeriodByKeyData, ResolveCompetitionPeriodByKeyVariables>;

interface ResolveCompetitionPeriodByKeyRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (vars: ResolveCompetitionPeriodByKeyVariables): QueryRef<ResolveCompetitionPeriodByKeyData, ResolveCompetitionPeriodByKeyVariables>;
}
export const resolveCompetitionPeriodByKeyRef: ResolveCompetitionPeriodByKeyRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `QueryRef` function.
```typescript
resolveCompetitionPeriodByKey(dc: DataConnect, vars: ResolveCompetitionPeriodByKeyVariables, options?: ExecuteQueryOptions): QueryPromise<ResolveCompetitionPeriodByKeyData, ResolveCompetitionPeriodByKeyVariables>;

interface ResolveCompetitionPeriodByKeyRef {
  ...
  (dc: DataConnect, vars: ResolveCompetitionPeriodByKeyVariables): QueryRef<ResolveCompetitionPeriodByKeyData, ResolveCompetitionPeriodByKeyVariables>;
}
export const resolveCompetitionPeriodByKeyRef: ResolveCompetitionPeriodByKeyRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the resolveCompetitionPeriodByKeyRef:
```typescript
const name = resolveCompetitionPeriodByKeyRef.operationName;
console.log(name);
```

### Variables
The `ResolveCompetitionPeriodByKey` query requires an argument of type `ResolveCompetitionPeriodByKeyVariables`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:

```typescript
export interface ResolveCompetitionPeriodByKeyVariables {
  periodKey: string;
}
```
### Return Type
Recall that executing the `ResolveCompetitionPeriodByKey` query returns a `QueryPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `ResolveCompetitionPeriodByKeyData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface ResolveCompetitionPeriodByKeyData {
  competitionPeriod?: {
    id: UUIDString;
    periodKey?: string | null;
    name: string;
    timeZone: string;
    schedule?: unknown | null;
    status: CompetitionPeriodStatus;
    startsAt: TimestampString;
    endsAt: TimestampString;
  } & CompetitionPeriod_Key;
}
```
### Using `ResolveCompetitionPeriodByKey`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, resolveCompetitionPeriodByKey, ResolveCompetitionPeriodByKeyVariables } from '@money-rank/dataconnect';

// The `ResolveCompetitionPeriodByKey` query requires an argument of type `ResolveCompetitionPeriodByKeyVariables`:
const resolveCompetitionPeriodByKeyVars: ResolveCompetitionPeriodByKeyVariables = {
  periodKey: ..., 
};

// Call the `resolveCompetitionPeriodByKey()` function to execute the query.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await resolveCompetitionPeriodByKey(resolveCompetitionPeriodByKeyVars);
// Variables can be defined inline as well.
const { data } = await resolveCompetitionPeriodByKey({ periodKey: ..., });

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await resolveCompetitionPeriodByKey(dataConnect, resolveCompetitionPeriodByKeyVars);

console.log(data.competitionPeriod);

// Or, you can use the `Promise` API.
resolveCompetitionPeriodByKey(resolveCompetitionPeriodByKeyVars).then((response) => {
  const data = response.data;
  console.log(data.competitionPeriod);
});
```

### Using `ResolveCompetitionPeriodByKey`'s `QueryRef` function

```typescript
import { getDataConnect, executeQuery } from 'firebase/data-connect';
import { connectorConfig, resolveCompetitionPeriodByKeyRef, ResolveCompetitionPeriodByKeyVariables } from '@money-rank/dataconnect';

// The `ResolveCompetitionPeriodByKey` query requires an argument of type `ResolveCompetitionPeriodByKeyVariables`:
const resolveCompetitionPeriodByKeyVars: ResolveCompetitionPeriodByKeyVariables = {
  periodKey: ..., 
};

// Call the `resolveCompetitionPeriodByKeyRef()` function to get a reference to the query.
const ref = resolveCompetitionPeriodByKeyRef(resolveCompetitionPeriodByKeyVars);
// Variables can be defined inline as well.
const ref = resolveCompetitionPeriodByKeyRef({ periodKey: ..., });

// You can also pass in a `DataConnect` instance to the `QueryRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = resolveCompetitionPeriodByKeyRef(dataConnect, resolveCompetitionPeriodByKeyVars);

// Call `executeQuery()` on the reference to execute the query.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeQuery(ref);

console.log(data.competitionPeriod);

// Or, you can use the `Promise` API.
executeQuery(ref).then((response) => {
  const data = response.data;
  console.log(data.competitionPeriod);
});
```

## GetActiveTestRunForUser
You can execute the `GetActiveTestRunForUser` query using the following action shortcut function, or by calling `executeQuery()` after calling the following `QueryRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
getActiveTestRunForUser(vars: GetActiveTestRunForUserVariables, options?: ExecuteQueryOptions): QueryPromise<GetActiveTestRunForUserData, GetActiveTestRunForUserVariables>;

interface GetActiveTestRunForUserRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (vars: GetActiveTestRunForUserVariables): QueryRef<GetActiveTestRunForUserData, GetActiveTestRunForUserVariables>;
}
export const getActiveTestRunForUserRef: GetActiveTestRunForUserRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `QueryRef` function.
```typescript
getActiveTestRunForUser(dc: DataConnect, vars: GetActiveTestRunForUserVariables, options?: ExecuteQueryOptions): QueryPromise<GetActiveTestRunForUserData, GetActiveTestRunForUserVariables>;

interface GetActiveTestRunForUserRef {
  ...
  (dc: DataConnect, vars: GetActiveTestRunForUserVariables): QueryRef<GetActiveTestRunForUserData, GetActiveTestRunForUserVariables>;
}
export const getActiveTestRunForUserRef: GetActiveTestRunForUserRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the getActiveTestRunForUserRef:
```typescript
const name = getActiveTestRunForUserRef.operationName;
console.log(name);
```

### Variables
The `GetActiveTestRunForUser` query requires an argument of type `GetActiveTestRunForUserVariables`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:

```typescript
export interface GetActiveTestRunForUserVariables {
  userUid: string;
}
```
### Return Type
Recall that executing the `GetActiveTestRunForUser` query returns a `QueryPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `GetActiveTestRunForUserData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface GetActiveTestRunForUserData {
  testRun?: unknown | null;
}
```
### Using `GetActiveTestRunForUser`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, getActiveTestRunForUser, GetActiveTestRunForUserVariables } from '@money-rank/dataconnect';

// The `GetActiveTestRunForUser` query requires an argument of type `GetActiveTestRunForUserVariables`:
const getActiveTestRunForUserVars: GetActiveTestRunForUserVariables = {
  userUid: ..., 
};

// Call the `getActiveTestRunForUser()` function to execute the query.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await getActiveTestRunForUser(getActiveTestRunForUserVars);
// Variables can be defined inline as well.
const { data } = await getActiveTestRunForUser({ userUid: ..., });

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await getActiveTestRunForUser(dataConnect, getActiveTestRunForUserVars);

console.log(data.testRun);

// Or, you can use the `Promise` API.
getActiveTestRunForUser(getActiveTestRunForUserVars).then((response) => {
  const data = response.data;
  console.log(data.testRun);
});
```

### Using `GetActiveTestRunForUser`'s `QueryRef` function

```typescript
import { getDataConnect, executeQuery } from 'firebase/data-connect';
import { connectorConfig, getActiveTestRunForUserRef, GetActiveTestRunForUserVariables } from '@money-rank/dataconnect';

// The `GetActiveTestRunForUser` query requires an argument of type `GetActiveTestRunForUserVariables`:
const getActiveTestRunForUserVars: GetActiveTestRunForUserVariables = {
  userUid: ..., 
};

// Call the `getActiveTestRunForUserRef()` function to get a reference to the query.
const ref = getActiveTestRunForUserRef(getActiveTestRunForUserVars);
// Variables can be defined inline as well.
const ref = getActiveTestRunForUserRef({ userUid: ..., });

// You can also pass in a `DataConnect` instance to the `QueryRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = getActiveTestRunForUserRef(dataConnect, getActiveTestRunForUserVars);

// Call `executeQuery()` on the reference to execute the query.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeQuery(ref);

console.log(data.testRun);

// Or, you can use the `Promise` API.
executeQuery(ref).then((response) => {
  const data = response.data;
  console.log(data.testRun);
});
```

## GetTeacherTestRun
You can execute the `GetTeacherTestRun` query using the following action shortcut function, or by calling `executeQuery()` after calling the following `QueryRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
getTeacherTestRun(vars: GetTeacherTestRunVariables, options?: ExecuteQueryOptions): QueryPromise<GetTeacherTestRunData, GetTeacherTestRunVariables>;

interface GetTeacherTestRunRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (vars: GetTeacherTestRunVariables): QueryRef<GetTeacherTestRunData, GetTeacherTestRunVariables>;
}
export const getTeacherTestRunRef: GetTeacherTestRunRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `QueryRef` function.
```typescript
getTeacherTestRun(dc: DataConnect, vars: GetTeacherTestRunVariables, options?: ExecuteQueryOptions): QueryPromise<GetTeacherTestRunData, GetTeacherTestRunVariables>;

interface GetTeacherTestRunRef {
  ...
  (dc: DataConnect, vars: GetTeacherTestRunVariables): QueryRef<GetTeacherTestRunData, GetTeacherTestRunVariables>;
}
export const getTeacherTestRunRef: GetTeacherTestRunRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the getTeacherTestRunRef:
```typescript
const name = getTeacherTestRunRef.operationName;
console.log(name);
```

### Variables
The `GetTeacherTestRun` query requires an argument of type `GetTeacherTestRunVariables`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:

```typescript
export interface GetTeacherTestRunVariables {
  actorUid: string;
}
```
### Return Type
Recall that executing the `GetTeacherTestRun` query returns a `QueryPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `GetTeacherTestRunData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface GetTeacherTestRunData {
  testRun?: unknown | null;
}
```
### Using `GetTeacherTestRun`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, getTeacherTestRun, GetTeacherTestRunVariables } from '@money-rank/dataconnect';

// The `GetTeacherTestRun` query requires an argument of type `GetTeacherTestRunVariables`:
const getTeacherTestRunVars: GetTeacherTestRunVariables = {
  actorUid: ..., 
};

// Call the `getTeacherTestRun()` function to execute the query.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await getTeacherTestRun(getTeacherTestRunVars);
// Variables can be defined inline as well.
const { data } = await getTeacherTestRun({ actorUid: ..., });

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await getTeacherTestRun(dataConnect, getTeacherTestRunVars);

console.log(data.testRun);

// Or, you can use the `Promise` API.
getTeacherTestRun(getTeacherTestRunVars).then((response) => {
  const data = response.data;
  console.log(data.testRun);
});
```

### Using `GetTeacherTestRun`'s `QueryRef` function

```typescript
import { getDataConnect, executeQuery } from 'firebase/data-connect';
import { connectorConfig, getTeacherTestRunRef, GetTeacherTestRunVariables } from '@money-rank/dataconnect';

// The `GetTeacherTestRun` query requires an argument of type `GetTeacherTestRunVariables`:
const getTeacherTestRunVars: GetTeacherTestRunVariables = {
  actorUid: ..., 
};

// Call the `getTeacherTestRunRef()` function to get a reference to the query.
const ref = getTeacherTestRunRef(getTeacherTestRunVars);
// Variables can be defined inline as well.
const ref = getTeacherTestRunRef({ actorUid: ..., });

// You can also pass in a `DataConnect` instance to the `QueryRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = getTeacherTestRunRef(dataConnect, getTeacherTestRunVars);

// Call `executeQuery()` on the reference to execute the query.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeQuery(ref);

console.log(data.testRun);

// Or, you can use the `Promise` API.
executeQuery(ref).then((response) => {
  const data = response.data;
  console.log(data.testRun);
});
```

## GetPilotExportRows
You can execute the `GetPilotExportRows` query using the following action shortcut function, or by calling `executeQuery()` after calling the following `QueryRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
getPilotExportRows(vars: GetPilotExportRowsVariables, options?: ExecuteQueryOptions): QueryPromise<GetPilotExportRowsData, GetPilotExportRowsVariables>;

interface GetPilotExportRowsRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (vars: GetPilotExportRowsVariables): QueryRef<GetPilotExportRowsData, GetPilotExportRowsVariables>;
}
export const getPilotExportRowsRef: GetPilotExportRowsRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `QueryRef` function.
```typescript
getPilotExportRows(dc: DataConnect, vars: GetPilotExportRowsVariables, options?: ExecuteQueryOptions): QueryPromise<GetPilotExportRowsData, GetPilotExportRowsVariables>;

interface GetPilotExportRowsRef {
  ...
  (dc: DataConnect, vars: GetPilotExportRowsVariables): QueryRef<GetPilotExportRowsData, GetPilotExportRowsVariables>;
}
export const getPilotExportRowsRef: GetPilotExportRowsRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the getPilotExportRowsRef:
```typescript
const name = getPilotExportRowsRef.operationName;
console.log(name);
```

### Variables
The `GetPilotExportRows` query requires an argument of type `GetPilotExportRowsVariables`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:

```typescript
export interface GetPilotExportRowsVariables {
  periodId: UUIDString;
}
```
### Return Type
Recall that executing the `GetPilotExportRows` query returns a `QueryPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `GetPilotExportRowsData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface GetPilotExportRowsData {
  attempts?: unknown[] | null;
  transactions?: unknown[] | null;
  audit?: unknown[] | null;
}
```
### Using `GetPilotExportRows`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, getPilotExportRows, GetPilotExportRowsVariables } from '@money-rank/dataconnect';

// The `GetPilotExportRows` query requires an argument of type `GetPilotExportRowsVariables`:
const getPilotExportRowsVars: GetPilotExportRowsVariables = {
  periodId: ..., 
};

// Call the `getPilotExportRows()` function to execute the query.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await getPilotExportRows(getPilotExportRowsVars);
// Variables can be defined inline as well.
const { data } = await getPilotExportRows({ periodId: ..., });

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await getPilotExportRows(dataConnect, getPilotExportRowsVars);

console.log(data.attempts);
console.log(data.transactions);
console.log(data.audit);

// Or, you can use the `Promise` API.
getPilotExportRows(getPilotExportRowsVars).then((response) => {
  const data = response.data;
  console.log(data.attempts);
  console.log(data.transactions);
  console.log(data.audit);
});
```

### Using `GetPilotExportRows`'s `QueryRef` function

```typescript
import { getDataConnect, executeQuery } from 'firebase/data-connect';
import { connectorConfig, getPilotExportRowsRef, GetPilotExportRowsVariables } from '@money-rank/dataconnect';

// The `GetPilotExportRows` query requires an argument of type `GetPilotExportRowsVariables`:
const getPilotExportRowsVars: GetPilotExportRowsVariables = {
  periodId: ..., 
};

// Call the `getPilotExportRowsRef()` function to get a reference to the query.
const ref = getPilotExportRowsRef(getPilotExportRowsVars);
// Variables can be defined inline as well.
const ref = getPilotExportRowsRef({ periodId: ..., });

// You can also pass in a `DataConnect` instance to the `QueryRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = getPilotExportRowsRef(dataConnect, getPilotExportRowsVars);

// Call `executeQuery()` on the reference to execute the query.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeQuery(ref);

console.log(data.attempts);
console.log(data.transactions);
console.log(data.audit);

// Or, you can use the `Promise` API.
executeQuery(ref).then((response) => {
  const data = response.data;
  console.log(data.attempts);
  console.log(data.transactions);
  console.log(data.audit);
});
```

## GetLoadTestCleanupStatus
You can execute the `GetLoadTestCleanupStatus` query using the following action shortcut function, or by calling `executeQuery()` after calling the following `QueryRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
getLoadTestCleanupStatus(vars: GetLoadTestCleanupStatusVariables, options?: ExecuteQueryOptions): QueryPromise<GetLoadTestCleanupStatusData, GetLoadTestCleanupStatusVariables>;

interface GetLoadTestCleanupStatusRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (vars: GetLoadTestCleanupStatusVariables): QueryRef<GetLoadTestCleanupStatusData, GetLoadTestCleanupStatusVariables>;
}
export const getLoadTestCleanupStatusRef: GetLoadTestCleanupStatusRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `QueryRef` function.
```typescript
getLoadTestCleanupStatus(dc: DataConnect, vars: GetLoadTestCleanupStatusVariables, options?: ExecuteQueryOptions): QueryPromise<GetLoadTestCleanupStatusData, GetLoadTestCleanupStatusVariables>;

interface GetLoadTestCleanupStatusRef {
  ...
  (dc: DataConnect, vars: GetLoadTestCleanupStatusVariables): QueryRef<GetLoadTestCleanupStatusData, GetLoadTestCleanupStatusVariables>;
}
export const getLoadTestCleanupStatusRef: GetLoadTestCleanupStatusRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the getLoadTestCleanupStatusRef:
```typescript
const name = getLoadTestCleanupStatusRef.operationName;
console.log(name);
```

### Variables
The `GetLoadTestCleanupStatus` query requires an argument of type `GetLoadTestCleanupStatusVariables`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:

```typescript
export interface GetLoadTestCleanupStatusVariables {
  runId: string;
}
```
### Return Type
Recall that executing the `GetLoadTestCleanupStatus` query returns a `QueryPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `GetLoadTestCleanupStatusData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface GetLoadTestCleanupStatusData {
  run?: {
    runId: string;
    status: string;
    requestedUsers: number;
    createdUsers: number;
    deletedDatabaseUsers: number;
    deletedAuthUsers: number;
    metrics?: unknown | null;
    startedAt: TimestampString;
    completedAt?: TimestampString | null;
    cleanedAt?: TimestampString | null;
  } & LoadTestRun_Key;
  remainingMarkedUsers?: unknown | null;
}
```
### Using `GetLoadTestCleanupStatus`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, getLoadTestCleanupStatus, GetLoadTestCleanupStatusVariables } from '@money-rank/dataconnect';

// The `GetLoadTestCleanupStatus` query requires an argument of type `GetLoadTestCleanupStatusVariables`:
const getLoadTestCleanupStatusVars: GetLoadTestCleanupStatusVariables = {
  runId: ..., 
};

// Call the `getLoadTestCleanupStatus()` function to execute the query.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await getLoadTestCleanupStatus(getLoadTestCleanupStatusVars);
// Variables can be defined inline as well.
const { data } = await getLoadTestCleanupStatus({ runId: ..., });

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await getLoadTestCleanupStatus(dataConnect, getLoadTestCleanupStatusVars);

console.log(data.run);
console.log(data.remainingMarkedUsers);

// Or, you can use the `Promise` API.
getLoadTestCleanupStatus(getLoadTestCleanupStatusVars).then((response) => {
  const data = response.data;
  console.log(data.run);
  console.log(data.remainingMarkedUsers);
});
```

### Using `GetLoadTestCleanupStatus`'s `QueryRef` function

```typescript
import { getDataConnect, executeQuery } from 'firebase/data-connect';
import { connectorConfig, getLoadTestCleanupStatusRef, GetLoadTestCleanupStatusVariables } from '@money-rank/dataconnect';

// The `GetLoadTestCleanupStatus` query requires an argument of type `GetLoadTestCleanupStatusVariables`:
const getLoadTestCleanupStatusVars: GetLoadTestCleanupStatusVariables = {
  runId: ..., 
};

// Call the `getLoadTestCleanupStatusRef()` function to get a reference to the query.
const ref = getLoadTestCleanupStatusRef(getLoadTestCleanupStatusVars);
// Variables can be defined inline as well.
const ref = getLoadTestCleanupStatusRef({ runId: ..., });

// You can also pass in a `DataConnect` instance to the `QueryRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = getLoadTestCleanupStatusRef(dataConnect, getLoadTestCleanupStatusVars);

// Call `executeQuery()` on the reference to execute the query.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeQuery(ref);

console.log(data.run);
console.log(data.remainingMarkedUsers);

// Or, you can use the `Promise` API.
executeQuery(ref).then((response) => {
  const data = response.data;
  console.log(data.run);
  console.log(data.remainingMarkedUsers);
});
```

## AuditFreshStartState
You can execute the `AuditFreshStartState` query using the following action shortcut function, or by calling `executeQuery()` after calling the following `QueryRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
auditFreshStartState(vars: AuditFreshStartStateVariables, options?: ExecuteQueryOptions): QueryPromise<AuditFreshStartStateData, AuditFreshStartStateVariables>;

interface AuditFreshStartStateRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (vars: AuditFreshStartStateVariables): QueryRef<AuditFreshStartStateData, AuditFreshStartStateVariables>;
}
export const auditFreshStartStateRef: AuditFreshStartStateRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `QueryRef` function.
```typescript
auditFreshStartState(dc: DataConnect, vars: AuditFreshStartStateVariables, options?: ExecuteQueryOptions): QueryPromise<AuditFreshStartStateData, AuditFreshStartStateVariables>;

interface AuditFreshStartStateRef {
  ...
  (dc: DataConnect, vars: AuditFreshStartStateVariables): QueryRef<AuditFreshStartStateData, AuditFreshStartStateVariables>;
}
export const auditFreshStartStateRef: AuditFreshStartStateRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the auditFreshStartStateRef:
```typescript
const name = auditFreshStartStateRef.operationName;
console.log(name);
```

### Variables
The `AuditFreshStartState` query requires an argument of type `AuditFreshStartStateVariables`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:

```typescript
export interface AuditFreshStartStateVariables {
  preservedTeacherEmail: string;
}
```
### Return Type
Recall that executing the `AuditFreshStartState` query returns a `QueryPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `AuditFreshStartStateData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface AuditFreshStartStateData {
  state?: unknown | null;
}
```
### Using `AuditFreshStartState`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, auditFreshStartState, AuditFreshStartStateVariables } from '@money-rank/dataconnect';

// The `AuditFreshStartState` query requires an argument of type `AuditFreshStartStateVariables`:
const auditFreshStartStateVars: AuditFreshStartStateVariables = {
  preservedTeacherEmail: ..., 
};

// Call the `auditFreshStartState()` function to execute the query.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await auditFreshStartState(auditFreshStartStateVars);
// Variables can be defined inline as well.
const { data } = await auditFreshStartState({ preservedTeacherEmail: ..., });

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await auditFreshStartState(dataConnect, auditFreshStartStateVars);

console.log(data.state);

// Or, you can use the `Promise` API.
auditFreshStartState(auditFreshStartStateVars).then((response) => {
  const data = response.data;
  console.log(data.state);
});
```

### Using `AuditFreshStartState`'s `QueryRef` function

```typescript
import { getDataConnect, executeQuery } from 'firebase/data-connect';
import { connectorConfig, auditFreshStartStateRef, AuditFreshStartStateVariables } from '@money-rank/dataconnect';

// The `AuditFreshStartState` query requires an argument of type `AuditFreshStartStateVariables`:
const auditFreshStartStateVars: AuditFreshStartStateVariables = {
  preservedTeacherEmail: ..., 
};

// Call the `auditFreshStartStateRef()` function to get a reference to the query.
const ref = auditFreshStartStateRef(auditFreshStartStateVars);
// Variables can be defined inline as well.
const ref = auditFreshStartStateRef({ preservedTeacherEmail: ..., });

// You can also pass in a `DataConnect` instance to the `QueryRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = auditFreshStartStateRef(dataConnect, auditFreshStartStateVars);

// Call `executeQuery()` on the reference to execute the query.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeQuery(ref);

console.log(data.state);

// Or, you can use the `Promise` API.
executeQuery(ref).then((response) => {
  const data = response.data;
  console.log(data.state);
});
```

## GetMyWorkshopContext
You can execute the `GetMyWorkshopContext` query using the following action shortcut function, or by calling `executeQuery()` after calling the following `QueryRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
getMyWorkshopContext(vars: GetMyWorkshopContextVariables, options?: ExecuteQueryOptions): QueryPromise<GetMyWorkshopContextData, GetMyWorkshopContextVariables>;

interface GetMyWorkshopContextRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (vars: GetMyWorkshopContextVariables): QueryRef<GetMyWorkshopContextData, GetMyWorkshopContextVariables>;
}
export const getMyWorkshopContextRef: GetMyWorkshopContextRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `QueryRef` function.
```typescript
getMyWorkshopContext(dc: DataConnect, vars: GetMyWorkshopContextVariables, options?: ExecuteQueryOptions): QueryPromise<GetMyWorkshopContextData, GetMyWorkshopContextVariables>;

interface GetMyWorkshopContextRef {
  ...
  (dc: DataConnect, vars: GetMyWorkshopContextVariables): QueryRef<GetMyWorkshopContextData, GetMyWorkshopContextVariables>;
}
export const getMyWorkshopContextRef: GetMyWorkshopContextRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the getMyWorkshopContextRef:
```typescript
const name = getMyWorkshopContextRef.operationName;
console.log(name);
```

### Variables
The `GetMyWorkshopContext` query requires an argument of type `GetMyWorkshopContextVariables`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:

```typescript
export interface GetMyWorkshopContextVariables {
  studentUid: string;
}
```
### Return Type
Recall that executing the `GetMyWorkshopContext` query returns a `QueryPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `GetMyWorkshopContextData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface GetMyWorkshopContextData {
  membership?: unknown | null;
}
```
### Using `GetMyWorkshopContext`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, getMyWorkshopContext, GetMyWorkshopContextVariables } from '@money-rank/dataconnect';

// The `GetMyWorkshopContext` query requires an argument of type `GetMyWorkshopContextVariables`:
const getMyWorkshopContextVars: GetMyWorkshopContextVariables = {
  studentUid: ..., 
};

// Call the `getMyWorkshopContext()` function to execute the query.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await getMyWorkshopContext(getMyWorkshopContextVars);
// Variables can be defined inline as well.
const { data } = await getMyWorkshopContext({ studentUid: ..., });

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await getMyWorkshopContext(dataConnect, getMyWorkshopContextVars);

console.log(data.membership);

// Or, you can use the `Promise` API.
getMyWorkshopContext(getMyWorkshopContextVars).then((response) => {
  const data = response.data;
  console.log(data.membership);
});
```

### Using `GetMyWorkshopContext`'s `QueryRef` function

```typescript
import { getDataConnect, executeQuery } from 'firebase/data-connect';
import { connectorConfig, getMyWorkshopContextRef, GetMyWorkshopContextVariables } from '@money-rank/dataconnect';

// The `GetMyWorkshopContext` query requires an argument of type `GetMyWorkshopContextVariables`:
const getMyWorkshopContextVars: GetMyWorkshopContextVariables = {
  studentUid: ..., 
};

// Call the `getMyWorkshopContextRef()` function to get a reference to the query.
const ref = getMyWorkshopContextRef(getMyWorkshopContextVars);
// Variables can be defined inline as well.
const ref = getMyWorkshopContextRef({ studentUid: ..., });

// You can also pass in a `DataConnect` instance to the `QueryRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = getMyWorkshopContextRef(dataConnect, getMyWorkshopContextVars);

// Call `executeQuery()` on the reference to execute the query.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeQuery(ref);

console.log(data.membership);

// Or, you can use the `Promise` API.
executeQuery(ref).then((response) => {
  const data = response.data;
  console.log(data.membership);
});
```

## ResolveWorkshopTeamByJoinCode
You can execute the `ResolveWorkshopTeamByJoinCode` query using the following action shortcut function, or by calling `executeQuery()` after calling the following `QueryRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
resolveWorkshopTeamByJoinCode(vars: ResolveWorkshopTeamByJoinCodeVariables, options?: ExecuteQueryOptions): QueryPromise<ResolveWorkshopTeamByJoinCodeData, ResolveWorkshopTeamByJoinCodeVariables>;

interface ResolveWorkshopTeamByJoinCodeRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (vars: ResolveWorkshopTeamByJoinCodeVariables): QueryRef<ResolveWorkshopTeamByJoinCodeData, ResolveWorkshopTeamByJoinCodeVariables>;
}
export const resolveWorkshopTeamByJoinCodeRef: ResolveWorkshopTeamByJoinCodeRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `QueryRef` function.
```typescript
resolveWorkshopTeamByJoinCode(dc: DataConnect, vars: ResolveWorkshopTeamByJoinCodeVariables, options?: ExecuteQueryOptions): QueryPromise<ResolveWorkshopTeamByJoinCodeData, ResolveWorkshopTeamByJoinCodeVariables>;

interface ResolveWorkshopTeamByJoinCodeRef {
  ...
  (dc: DataConnect, vars: ResolveWorkshopTeamByJoinCodeVariables): QueryRef<ResolveWorkshopTeamByJoinCodeData, ResolveWorkshopTeamByJoinCodeVariables>;
}
export const resolveWorkshopTeamByJoinCodeRef: ResolveWorkshopTeamByJoinCodeRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the resolveWorkshopTeamByJoinCodeRef:
```typescript
const name = resolveWorkshopTeamByJoinCodeRef.operationName;
console.log(name);
```

### Variables
The `ResolveWorkshopTeamByJoinCode` query requires an argument of type `ResolveWorkshopTeamByJoinCodeVariables`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:

```typescript
export interface ResolveWorkshopTeamByJoinCodeVariables {
  joinCode: string;
}
```
### Return Type
Recall that executing the `ResolveWorkshopTeamByJoinCode` query returns a `QueryPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `ResolveWorkshopTeamByJoinCodeData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface ResolveWorkshopTeamByJoinCodeData {
  team?: unknown | null;
}
```
### Using `ResolveWorkshopTeamByJoinCode`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, resolveWorkshopTeamByJoinCode, ResolveWorkshopTeamByJoinCodeVariables } from '@money-rank/dataconnect';

// The `ResolveWorkshopTeamByJoinCode` query requires an argument of type `ResolveWorkshopTeamByJoinCodeVariables`:
const resolveWorkshopTeamByJoinCodeVars: ResolveWorkshopTeamByJoinCodeVariables = {
  joinCode: ..., 
};

// Call the `resolveWorkshopTeamByJoinCode()` function to execute the query.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await resolveWorkshopTeamByJoinCode(resolveWorkshopTeamByJoinCodeVars);
// Variables can be defined inline as well.
const { data } = await resolveWorkshopTeamByJoinCode({ joinCode: ..., });

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await resolveWorkshopTeamByJoinCode(dataConnect, resolveWorkshopTeamByJoinCodeVars);

console.log(data.team);

// Or, you can use the `Promise` API.
resolveWorkshopTeamByJoinCode(resolveWorkshopTeamByJoinCodeVars).then((response) => {
  const data = response.data;
  console.log(data.team);
});
```

### Using `ResolveWorkshopTeamByJoinCode`'s `QueryRef` function

```typescript
import { getDataConnect, executeQuery } from 'firebase/data-connect';
import { connectorConfig, resolveWorkshopTeamByJoinCodeRef, ResolveWorkshopTeamByJoinCodeVariables } from '@money-rank/dataconnect';

// The `ResolveWorkshopTeamByJoinCode` query requires an argument of type `ResolveWorkshopTeamByJoinCodeVariables`:
const resolveWorkshopTeamByJoinCodeVars: ResolveWorkshopTeamByJoinCodeVariables = {
  joinCode: ..., 
};

// Call the `resolveWorkshopTeamByJoinCodeRef()` function to get a reference to the query.
const ref = resolveWorkshopTeamByJoinCodeRef(resolveWorkshopTeamByJoinCodeVars);
// Variables can be defined inline as well.
const ref = resolveWorkshopTeamByJoinCodeRef({ joinCode: ..., });

// You can also pass in a `DataConnect` instance to the `QueryRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = resolveWorkshopTeamByJoinCodeRef(dataConnect, resolveWorkshopTeamByJoinCodeVars);

// Call `executeQuery()` on the reference to execute the query.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeQuery(ref);

console.log(data.team);

// Or, you can use the `Promise` API.
executeQuery(ref).then((response) => {
  const data = response.data;
  console.log(data.team);
});
```

## ListWorkshopEventsForTeacher
You can execute the `ListWorkshopEventsForTeacher` query using the following action shortcut function, or by calling `executeQuery()` after calling the following `QueryRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
listWorkshopEventsForTeacher(vars: ListWorkshopEventsForTeacherVariables, options?: ExecuteQueryOptions): QueryPromise<ListWorkshopEventsForTeacherData, ListWorkshopEventsForTeacherVariables>;

interface ListWorkshopEventsForTeacherRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (vars: ListWorkshopEventsForTeacherVariables): QueryRef<ListWorkshopEventsForTeacherData, ListWorkshopEventsForTeacherVariables>;
}
export const listWorkshopEventsForTeacherRef: ListWorkshopEventsForTeacherRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `QueryRef` function.
```typescript
listWorkshopEventsForTeacher(dc: DataConnect, vars: ListWorkshopEventsForTeacherVariables, options?: ExecuteQueryOptions): QueryPromise<ListWorkshopEventsForTeacherData, ListWorkshopEventsForTeacherVariables>;

interface ListWorkshopEventsForTeacherRef {
  ...
  (dc: DataConnect, vars: ListWorkshopEventsForTeacherVariables): QueryRef<ListWorkshopEventsForTeacherData, ListWorkshopEventsForTeacherVariables>;
}
export const listWorkshopEventsForTeacherRef: ListWorkshopEventsForTeacherRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the listWorkshopEventsForTeacherRef:
```typescript
const name = listWorkshopEventsForTeacherRef.operationName;
console.log(name);
```

### Variables
The `ListWorkshopEventsForTeacher` query requires an argument of type `ListWorkshopEventsForTeacherVariables`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:

```typescript
export interface ListWorkshopEventsForTeacherVariables {
  actorUid: string;
}
```
### Return Type
Recall that executing the `ListWorkshopEventsForTeacher` query returns a `QueryPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `ListWorkshopEventsForTeacherData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface ListWorkshopEventsForTeacherData {
  events?: unknown[] | null;
}
```
### Using `ListWorkshopEventsForTeacher`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, listWorkshopEventsForTeacher, ListWorkshopEventsForTeacherVariables } from '@money-rank/dataconnect';

// The `ListWorkshopEventsForTeacher` query requires an argument of type `ListWorkshopEventsForTeacherVariables`:
const listWorkshopEventsForTeacherVars: ListWorkshopEventsForTeacherVariables = {
  actorUid: ..., 
};

// Call the `listWorkshopEventsForTeacher()` function to execute the query.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await listWorkshopEventsForTeacher(listWorkshopEventsForTeacherVars);
// Variables can be defined inline as well.
const { data } = await listWorkshopEventsForTeacher({ actorUid: ..., });

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await listWorkshopEventsForTeacher(dataConnect, listWorkshopEventsForTeacherVars);

console.log(data.events);

// Or, you can use the `Promise` API.
listWorkshopEventsForTeacher(listWorkshopEventsForTeacherVars).then((response) => {
  const data = response.data;
  console.log(data.events);
});
```

### Using `ListWorkshopEventsForTeacher`'s `QueryRef` function

```typescript
import { getDataConnect, executeQuery } from 'firebase/data-connect';
import { connectorConfig, listWorkshopEventsForTeacherRef, ListWorkshopEventsForTeacherVariables } from '@money-rank/dataconnect';

// The `ListWorkshopEventsForTeacher` query requires an argument of type `ListWorkshopEventsForTeacherVariables`:
const listWorkshopEventsForTeacherVars: ListWorkshopEventsForTeacherVariables = {
  actorUid: ..., 
};

// Call the `listWorkshopEventsForTeacherRef()` function to get a reference to the query.
const ref = listWorkshopEventsForTeacherRef(listWorkshopEventsForTeacherVars);
// Variables can be defined inline as well.
const ref = listWorkshopEventsForTeacherRef({ actorUid: ..., });

// You can also pass in a `DataConnect` instance to the `QueryRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = listWorkshopEventsForTeacherRef(dataConnect, listWorkshopEventsForTeacherVars);

// Call `executeQuery()` on the reference to execute the query.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeQuery(ref);

console.log(data.events);

// Or, you can use the `Promise` API.
executeQuery(ref).then((response) => {
  const data = response.data;
  console.log(data.events);
});
```

## ListWorkshopTeamsForTeacher
You can execute the `ListWorkshopTeamsForTeacher` query using the following action shortcut function, or by calling `executeQuery()` after calling the following `QueryRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
listWorkshopTeamsForTeacher(vars: ListWorkshopTeamsForTeacherVariables, options?: ExecuteQueryOptions): QueryPromise<ListWorkshopTeamsForTeacherData, ListWorkshopTeamsForTeacherVariables>;

interface ListWorkshopTeamsForTeacherRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (vars: ListWorkshopTeamsForTeacherVariables): QueryRef<ListWorkshopTeamsForTeacherData, ListWorkshopTeamsForTeacherVariables>;
}
export const listWorkshopTeamsForTeacherRef: ListWorkshopTeamsForTeacherRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `QueryRef` function.
```typescript
listWorkshopTeamsForTeacher(dc: DataConnect, vars: ListWorkshopTeamsForTeacherVariables, options?: ExecuteQueryOptions): QueryPromise<ListWorkshopTeamsForTeacherData, ListWorkshopTeamsForTeacherVariables>;

interface ListWorkshopTeamsForTeacherRef {
  ...
  (dc: DataConnect, vars: ListWorkshopTeamsForTeacherVariables): QueryRef<ListWorkshopTeamsForTeacherData, ListWorkshopTeamsForTeacherVariables>;
}
export const listWorkshopTeamsForTeacherRef: ListWorkshopTeamsForTeacherRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the listWorkshopTeamsForTeacherRef:
```typescript
const name = listWorkshopTeamsForTeacherRef.operationName;
console.log(name);
```

### Variables
The `ListWorkshopTeamsForTeacher` query requires an argument of type `ListWorkshopTeamsForTeacherVariables`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:

```typescript
export interface ListWorkshopTeamsForTeacherVariables {
  actorUid: string;
  eventId: UUIDString;
}
```
### Return Type
Recall that executing the `ListWorkshopTeamsForTeacher` query returns a `QueryPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `ListWorkshopTeamsForTeacherData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface ListWorkshopTeamsForTeacherData {
  teams?: unknown[] | null;
}
```
### Using `ListWorkshopTeamsForTeacher`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, listWorkshopTeamsForTeacher, ListWorkshopTeamsForTeacherVariables } from '@money-rank/dataconnect';

// The `ListWorkshopTeamsForTeacher` query requires an argument of type `ListWorkshopTeamsForTeacherVariables`:
const listWorkshopTeamsForTeacherVars: ListWorkshopTeamsForTeacherVariables = {
  actorUid: ..., 
  eventId: ..., 
};

// Call the `listWorkshopTeamsForTeacher()` function to execute the query.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await listWorkshopTeamsForTeacher(listWorkshopTeamsForTeacherVars);
// Variables can be defined inline as well.
const { data } = await listWorkshopTeamsForTeacher({ actorUid: ..., eventId: ..., });

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await listWorkshopTeamsForTeacher(dataConnect, listWorkshopTeamsForTeacherVars);

console.log(data.teams);

// Or, you can use the `Promise` API.
listWorkshopTeamsForTeacher(listWorkshopTeamsForTeacherVars).then((response) => {
  const data = response.data;
  console.log(data.teams);
});
```

### Using `ListWorkshopTeamsForTeacher`'s `QueryRef` function

```typescript
import { getDataConnect, executeQuery } from 'firebase/data-connect';
import { connectorConfig, listWorkshopTeamsForTeacherRef, ListWorkshopTeamsForTeacherVariables } from '@money-rank/dataconnect';

// The `ListWorkshopTeamsForTeacher` query requires an argument of type `ListWorkshopTeamsForTeacherVariables`:
const listWorkshopTeamsForTeacherVars: ListWorkshopTeamsForTeacherVariables = {
  actorUid: ..., 
  eventId: ..., 
};

// Call the `listWorkshopTeamsForTeacherRef()` function to get a reference to the query.
const ref = listWorkshopTeamsForTeacherRef(listWorkshopTeamsForTeacherVars);
// Variables can be defined inline as well.
const ref = listWorkshopTeamsForTeacherRef({ actorUid: ..., eventId: ..., });

// You can also pass in a `DataConnect` instance to the `QueryRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = listWorkshopTeamsForTeacherRef(dataConnect, listWorkshopTeamsForTeacherVars);

// Call `executeQuery()` on the reference to execute the query.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeQuery(ref);

console.log(data.teams);

// Or, you can use the `Promise` API.
executeQuery(ref).then((response) => {
  const data = response.data;
  console.log(data.teams);
});
```

## GetWorkshopRankings
You can execute the `GetWorkshopRankings` query using the following action shortcut function, or by calling `executeQuery()` after calling the following `QueryRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
getWorkshopRankings(vars: GetWorkshopRankingsVariables, options?: ExecuteQueryOptions): QueryPromise<GetWorkshopRankingsData, GetWorkshopRankingsVariables>;

interface GetWorkshopRankingsRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (vars: GetWorkshopRankingsVariables): QueryRef<GetWorkshopRankingsData, GetWorkshopRankingsVariables>;
}
export const getWorkshopRankingsRef: GetWorkshopRankingsRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `QueryRef` function.
```typescript
getWorkshopRankings(dc: DataConnect, vars: GetWorkshopRankingsVariables, options?: ExecuteQueryOptions): QueryPromise<GetWorkshopRankingsData, GetWorkshopRankingsVariables>;

interface GetWorkshopRankingsRef {
  ...
  (dc: DataConnect, vars: GetWorkshopRankingsVariables): QueryRef<GetWorkshopRankingsData, GetWorkshopRankingsVariables>;
}
export const getWorkshopRankingsRef: GetWorkshopRankingsRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the getWorkshopRankingsRef:
```typescript
const name = getWorkshopRankingsRef.operationName;
console.log(name);
```

### Variables
The `GetWorkshopRankings` query requires an argument of type `GetWorkshopRankingsVariables`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:

```typescript
export interface GetWorkshopRankingsVariables {
  eventId: UUIDString;
}
```
### Return Type
Recall that executing the `GetWorkshopRankings` query returns a `QueryPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `GetWorkshopRankingsData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface GetWorkshopRankingsData {
  individualRanking?: unknown[] | null;
  teamRanking?: unknown[] | null;
}
```
### Using `GetWorkshopRankings`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, getWorkshopRankings, GetWorkshopRankingsVariables } from '@money-rank/dataconnect';

// The `GetWorkshopRankings` query requires an argument of type `GetWorkshopRankingsVariables`:
const getWorkshopRankingsVars: GetWorkshopRankingsVariables = {
  eventId: ..., 
};

// Call the `getWorkshopRankings()` function to execute the query.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await getWorkshopRankings(getWorkshopRankingsVars);
// Variables can be defined inline as well.
const { data } = await getWorkshopRankings({ eventId: ..., });

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await getWorkshopRankings(dataConnect, getWorkshopRankingsVars);

console.log(data.individualRanking);
console.log(data.teamRanking);

// Or, you can use the `Promise` API.
getWorkshopRankings(getWorkshopRankingsVars).then((response) => {
  const data = response.data;
  console.log(data.individualRanking);
  console.log(data.teamRanking);
});
```

### Using `GetWorkshopRankings`'s `QueryRef` function

```typescript
import { getDataConnect, executeQuery } from 'firebase/data-connect';
import { connectorConfig, getWorkshopRankingsRef, GetWorkshopRankingsVariables } from '@money-rank/dataconnect';

// The `GetWorkshopRankings` query requires an argument of type `GetWorkshopRankingsVariables`:
const getWorkshopRankingsVars: GetWorkshopRankingsVariables = {
  eventId: ..., 
};

// Call the `getWorkshopRankingsRef()` function to get a reference to the query.
const ref = getWorkshopRankingsRef(getWorkshopRankingsVars);
// Variables can be defined inline as well.
const ref = getWorkshopRankingsRef({ eventId: ..., });

// You can also pass in a `DataConnect` instance to the `QueryRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = getWorkshopRankingsRef(dataConnect, getWorkshopRankingsVars);

// Call `executeQuery()` on the reference to execute the query.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeQuery(ref);

console.log(data.individualRanking);
console.log(data.teamRanking);

// Or, you can use the `Promise` API.
executeQuery(ref).then((response) => {
  const data = response.data;
  console.log(data.individualRanking);
  console.log(data.teamRanking);
});
```

## GetWorkshopTeacherDashboard
You can execute the `GetWorkshopTeacherDashboard` query using the following action shortcut function, or by calling `executeQuery()` after calling the following `QueryRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
getWorkshopTeacherDashboard(vars: GetWorkshopTeacherDashboardVariables, options?: ExecuteQueryOptions): QueryPromise<GetWorkshopTeacherDashboardData, GetWorkshopTeacherDashboardVariables>;

interface GetWorkshopTeacherDashboardRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (vars: GetWorkshopTeacherDashboardVariables): QueryRef<GetWorkshopTeacherDashboardData, GetWorkshopTeacherDashboardVariables>;
}
export const getWorkshopTeacherDashboardRef: GetWorkshopTeacherDashboardRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `QueryRef` function.
```typescript
getWorkshopTeacherDashboard(dc: DataConnect, vars: GetWorkshopTeacherDashboardVariables, options?: ExecuteQueryOptions): QueryPromise<GetWorkshopTeacherDashboardData, GetWorkshopTeacherDashboardVariables>;

interface GetWorkshopTeacherDashboardRef {
  ...
  (dc: DataConnect, vars: GetWorkshopTeacherDashboardVariables): QueryRef<GetWorkshopTeacherDashboardData, GetWorkshopTeacherDashboardVariables>;
}
export const getWorkshopTeacherDashboardRef: GetWorkshopTeacherDashboardRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the getWorkshopTeacherDashboardRef:
```typescript
const name = getWorkshopTeacherDashboardRef.operationName;
console.log(name);
```

### Variables
The `GetWorkshopTeacherDashboard` query requires an argument of type `GetWorkshopTeacherDashboardVariables`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:

```typescript
export interface GetWorkshopTeacherDashboardVariables {
  actorUid: string;
  eventId: UUIDString;
}
```
### Return Type
Recall that executing the `GetWorkshopTeacherDashboard` query returns a `QueryPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `GetWorkshopTeacherDashboardData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface GetWorkshopTeacherDashboardData {
  summary?: unknown | null;
  activityMetrics?: unknown[] | null;
  studentMetrics?: unknown[] | null;
}
```
### Using `GetWorkshopTeacherDashboard`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, getWorkshopTeacherDashboard, GetWorkshopTeacherDashboardVariables } from '@money-rank/dataconnect';

// The `GetWorkshopTeacherDashboard` query requires an argument of type `GetWorkshopTeacherDashboardVariables`:
const getWorkshopTeacherDashboardVars: GetWorkshopTeacherDashboardVariables = {
  actorUid: ..., 
  eventId: ..., 
};

// Call the `getWorkshopTeacherDashboard()` function to execute the query.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await getWorkshopTeacherDashboard(getWorkshopTeacherDashboardVars);
// Variables can be defined inline as well.
const { data } = await getWorkshopTeacherDashboard({ actorUid: ..., eventId: ..., });

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await getWorkshopTeacherDashboard(dataConnect, getWorkshopTeacherDashboardVars);

console.log(data.summary);
console.log(data.activityMetrics);
console.log(data.studentMetrics);

// Or, you can use the `Promise` API.
getWorkshopTeacherDashboard(getWorkshopTeacherDashboardVars).then((response) => {
  const data = response.data;
  console.log(data.summary);
  console.log(data.activityMetrics);
  console.log(data.studentMetrics);
});
```

### Using `GetWorkshopTeacherDashboard`'s `QueryRef` function

```typescript
import { getDataConnect, executeQuery } from 'firebase/data-connect';
import { connectorConfig, getWorkshopTeacherDashboardRef, GetWorkshopTeacherDashboardVariables } from '@money-rank/dataconnect';

// The `GetWorkshopTeacherDashboard` query requires an argument of type `GetWorkshopTeacherDashboardVariables`:
const getWorkshopTeacherDashboardVars: GetWorkshopTeacherDashboardVariables = {
  actorUid: ..., 
  eventId: ..., 
};

// Call the `getWorkshopTeacherDashboardRef()` function to get a reference to the query.
const ref = getWorkshopTeacherDashboardRef(getWorkshopTeacherDashboardVars);
// Variables can be defined inline as well.
const ref = getWorkshopTeacherDashboardRef({ actorUid: ..., eventId: ..., });

// You can also pass in a `DataConnect` instance to the `QueryRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = getWorkshopTeacherDashboardRef(dataConnect, getWorkshopTeacherDashboardVars);

// Call `executeQuery()` on the reference to execute the query.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeQuery(ref);

console.log(data.summary);
console.log(data.activityMetrics);
console.log(data.studentMetrics);

// Or, you can use the `Promise` API.
executeQuery(ref).then((response) => {
  const data = response.data;
  console.log(data.summary);
  console.log(data.activityMetrics);
  console.log(data.studentMetrics);
});
```

## GetUserAccess
You can execute the `GetUserAccess` query using the following action shortcut function, or by calling `executeQuery()` after calling the following `QueryRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
getUserAccess(vars: GetUserAccessVariables, options?: ExecuteQueryOptions): QueryPromise<GetUserAccessData, GetUserAccessVariables>;

interface GetUserAccessRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (vars: GetUserAccessVariables): QueryRef<GetUserAccessData, GetUserAccessVariables>;
}
export const getUserAccessRef: GetUserAccessRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `QueryRef` function.
```typescript
getUserAccess(dc: DataConnect, vars: GetUserAccessVariables, options?: ExecuteQueryOptions): QueryPromise<GetUserAccessData, GetUserAccessVariables>;

interface GetUserAccessRef {
  ...
  (dc: DataConnect, vars: GetUserAccessVariables): QueryRef<GetUserAccessData, GetUserAccessVariables>;
}
export const getUserAccessRef: GetUserAccessRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the getUserAccessRef:
```typescript
const name = getUserAccessRef.operationName;
console.log(name);
```

### Variables
The `GetUserAccess` query requires an argument of type `GetUserAccessVariables`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:

```typescript
export interface GetUserAccessVariables {
  uid: string;
}
```
### Return Type
Recall that executing the `GetUserAccess` query returns a `QueryPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `GetUserAccessData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface GetUserAccessData {
  access?: unknown[] | null;
}
```
### Using `GetUserAccess`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, getUserAccess, GetUserAccessVariables } from '@money-rank/dataconnect';

// The `GetUserAccess` query requires an argument of type `GetUserAccessVariables`:
const getUserAccessVars: GetUserAccessVariables = {
  uid: ..., 
};

// Call the `getUserAccess()` function to execute the query.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await getUserAccess(getUserAccessVars);
// Variables can be defined inline as well.
const { data } = await getUserAccess({ uid: ..., });

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await getUserAccess(dataConnect, getUserAccessVars);

console.log(data.access);

// Or, you can use the `Promise` API.
getUserAccess(getUserAccessVars).then((response) => {
  const data = response.data;
  console.log(data.access);
});
```

### Using `GetUserAccess`'s `QueryRef` function

```typescript
import { getDataConnect, executeQuery } from 'firebase/data-connect';
import { connectorConfig, getUserAccessRef, GetUserAccessVariables } from '@money-rank/dataconnect';

// The `GetUserAccess` query requires an argument of type `GetUserAccessVariables`:
const getUserAccessVars: GetUserAccessVariables = {
  uid: ..., 
};

// Call the `getUserAccessRef()` function to get a reference to the query.
const ref = getUserAccessRef(getUserAccessVars);
// Variables can be defined inline as well.
const ref = getUserAccessRef({ uid: ..., });

// You can also pass in a `DataConnect` instance to the `QueryRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = getUserAccessRef(dataConnect, getUserAccessVars);

// Call `executeQuery()` on the reference to execute the query.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeQuery(ref);

console.log(data.access);

// Or, you can use the `Promise` API.
executeQuery(ref).then((response) => {
  const data = response.data;
  console.log(data.access);
});
```

## GetAdminOverview
You can execute the `GetAdminOverview` query using the following action shortcut function, or by calling `executeQuery()` after calling the following `QueryRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
getAdminOverview(options?: ExecuteQueryOptions): QueryPromise<GetAdminOverviewData, undefined>;

interface GetAdminOverviewRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (): QueryRef<GetAdminOverviewData, undefined>;
}
export const getAdminOverviewRef: GetAdminOverviewRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `QueryRef` function.
```typescript
getAdminOverview(dc: DataConnect, options?: ExecuteQueryOptions): QueryPromise<GetAdminOverviewData, undefined>;

interface GetAdminOverviewRef {
  ...
  (dc: DataConnect): QueryRef<GetAdminOverviewData, undefined>;
}
export const getAdminOverviewRef: GetAdminOverviewRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the getAdminOverviewRef:
```typescript
const name = getAdminOverviewRef.operationName;
console.log(name);
```

### Variables
The `GetAdminOverview` query has no variables.
### Return Type
Recall that executing the `GetAdminOverview` query returns a `QueryPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `GetAdminOverviewData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface GetAdminOverviewData {
  schools?: unknown[] | null;
  users?: unknown[] | null;
  invites?: unknown[] | null;
  workshops?: unknown[] | null;
}
```
### Using `GetAdminOverview`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, getAdminOverview } from '@money-rank/dataconnect';


// Call the `getAdminOverview()` function to execute the query.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await getAdminOverview();

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await getAdminOverview(dataConnect);

console.log(data.schools);
console.log(data.users);
console.log(data.invites);
console.log(data.workshops);

// Or, you can use the `Promise` API.
getAdminOverview().then((response) => {
  const data = response.data;
  console.log(data.schools);
  console.log(data.users);
  console.log(data.invites);
  console.log(data.workshops);
});
```

### Using `GetAdminOverview`'s `QueryRef` function

```typescript
import { getDataConnect, executeQuery } from 'firebase/data-connect';
import { connectorConfig, getAdminOverviewRef } from '@money-rank/dataconnect';


// Call the `getAdminOverviewRef()` function to get a reference to the query.
const ref = getAdminOverviewRef();

// You can also pass in a `DataConnect` instance to the `QueryRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = getAdminOverviewRef(dataConnect);

// Call `executeQuery()` on the reference to execute the query.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeQuery(ref);

console.log(data.schools);
console.log(data.users);
console.log(data.invites);
console.log(data.workshops);

// Or, you can use the `Promise` API.
executeQuery(ref).then((response) => {
  const data = response.data;
  console.log(data.schools);
  console.log(data.users);
  console.log(data.invites);
  console.log(data.workshops);
});
```

## GetStaffInviteStatus
You can execute the `GetStaffInviteStatus` query using the following action shortcut function, or by calling `executeQuery()` after calling the following `QueryRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
getStaffInviteStatus(vars: GetStaffInviteStatusVariables, options?: ExecuteQueryOptions): QueryPromise<GetStaffInviteStatusData, GetStaffInviteStatusVariables>;

interface GetStaffInviteStatusRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (vars: GetStaffInviteStatusVariables): QueryRef<GetStaffInviteStatusData, GetStaffInviteStatusVariables>;
}
export const getStaffInviteStatusRef: GetStaffInviteStatusRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `QueryRef` function.
```typescript
getStaffInviteStatus(dc: DataConnect, vars: GetStaffInviteStatusVariables, options?: ExecuteQueryOptions): QueryPromise<GetStaffInviteStatusData, GetStaffInviteStatusVariables>;

interface GetStaffInviteStatusRef {
  ...
  (dc: DataConnect, vars: GetStaffInviteStatusVariables): QueryRef<GetStaffInviteStatusData, GetStaffInviteStatusVariables>;
}
export const getStaffInviteStatusRef: GetStaffInviteStatusRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the getStaffInviteStatusRef:
```typescript
const name = getStaffInviteStatusRef.operationName;
console.log(name);
```

### Variables
The `GetStaffInviteStatus` query requires an argument of type `GetStaffInviteStatusVariables`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:

```typescript
export interface GetStaffInviteStatusVariables {
  email: string;
}
```
### Return Type
Recall that executing the `GetStaffInviteStatus` query returns a `QueryPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `GetStaffInviteStatusData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface GetStaffInviteStatusData {
  invite?: unknown[] | null;
}
```
### Using `GetStaffInviteStatus`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, getStaffInviteStatus, GetStaffInviteStatusVariables } from '@money-rank/dataconnect';

// The `GetStaffInviteStatus` query requires an argument of type `GetStaffInviteStatusVariables`:
const getStaffInviteStatusVars: GetStaffInviteStatusVariables = {
  email: ..., 
};

// Call the `getStaffInviteStatus()` function to execute the query.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await getStaffInviteStatus(getStaffInviteStatusVars);
// Variables can be defined inline as well.
const { data } = await getStaffInviteStatus({ email: ..., });

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await getStaffInviteStatus(dataConnect, getStaffInviteStatusVars);

console.log(data.invite);

// Or, you can use the `Promise` API.
getStaffInviteStatus(getStaffInviteStatusVars).then((response) => {
  const data = response.data;
  console.log(data.invite);
});
```

### Using `GetStaffInviteStatus`'s `QueryRef` function

```typescript
import { getDataConnect, executeQuery } from 'firebase/data-connect';
import { connectorConfig, getStaffInviteStatusRef, GetStaffInviteStatusVariables } from '@money-rank/dataconnect';

// The `GetStaffInviteStatus` query requires an argument of type `GetStaffInviteStatusVariables`:
const getStaffInviteStatusVars: GetStaffInviteStatusVariables = {
  email: ..., 
};

// Call the `getStaffInviteStatusRef()` function to get a reference to the query.
const ref = getStaffInviteStatusRef(getStaffInviteStatusVars);
// Variables can be defined inline as well.
const ref = getStaffInviteStatusRef({ email: ..., });

// You can also pass in a `DataConnect` instance to the `QueryRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = getStaffInviteStatusRef(dataConnect, getStaffInviteStatusVars);

// Call `executeQuery()` on the reference to execute the query.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeQuery(ref);

console.log(data.invite);

// Or, you can use the `Promise` API.
executeQuery(ref).then((response) => {
  const data = response.data;
  console.log(data.invite);
});
```

# Mutations

There are two ways to execute a Data Connect Mutation using the generated Web SDK:
- Using a Mutation Reference function, which returns a `MutationRef`
  - The `MutationRef` can be used as an argument to `executeMutation()`, which will execute the Mutation and return a `MutationPromise`
- Using an action shortcut function, which returns a `MutationPromise`
  - Calling the action shortcut function will execute the Mutation and return a `MutationPromise`

The following is true for both the action shortcut function and the `MutationRef` function:
- The `MutationPromise` returned will resolve to the result of the Mutation once it has finished executing
- If the Mutation accepts arguments, both the action shortcut function and the `MutationRef` function accept a single argument: an object that contains all the required variables (and the optional variables) for the Mutation
- Both functions can be called with or without passing in a `DataConnect` instance as an argument. If no `DataConnect` argument is passed in, then the generated SDK will call `getDataConnect(connectorConfig)` behind the scenes for you.

Below are examples of how to use the `money-rank-connector` connector's generated functions to execute each mutation. You can also follow the examples from the [Data Connect documentation](https://firebase.google.com/docs/data-connect/web-sdk#using-mutations).

## UpsertMyProfileWithAvatar
You can execute the `UpsertMyProfileWithAvatar` mutation using the following action shortcut function, or by calling `executeMutation()` after calling the following `MutationRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
upsertMyProfileWithAvatar(vars: UpsertMyProfileWithAvatarVariables): MutationPromise<UpsertMyProfileWithAvatarData, UpsertMyProfileWithAvatarVariables>;

interface UpsertMyProfileWithAvatarRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (vars: UpsertMyProfileWithAvatarVariables): MutationRef<UpsertMyProfileWithAvatarData, UpsertMyProfileWithAvatarVariables>;
}
export const upsertMyProfileWithAvatarRef: UpsertMyProfileWithAvatarRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `MutationRef` function.
```typescript
upsertMyProfileWithAvatar(dc: DataConnect, vars: UpsertMyProfileWithAvatarVariables): MutationPromise<UpsertMyProfileWithAvatarData, UpsertMyProfileWithAvatarVariables>;

interface UpsertMyProfileWithAvatarRef {
  ...
  (dc: DataConnect, vars: UpsertMyProfileWithAvatarVariables): MutationRef<UpsertMyProfileWithAvatarData, UpsertMyProfileWithAvatarVariables>;
}
export const upsertMyProfileWithAvatarRef: UpsertMyProfileWithAvatarRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the upsertMyProfileWithAvatarRef:
```typescript
const name = upsertMyProfileWithAvatarRef.operationName;
console.log(name);
```

### Variables
The `UpsertMyProfileWithAvatar` mutation requires an argument of type `UpsertMyProfileWithAvatarVariables`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:

```typescript
export interface UpsertMyProfileWithAvatarVariables {
  preferredName: string;
  classGroup: StudentClass;
  avatarId: ProfessionalAvatar;
}
```
### Return Type
Recall that executing the `UpsertMyProfileWithAvatar` mutation returns a `MutationPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `UpsertMyProfileWithAvatarData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface UpsertMyProfileWithAvatarData {
  user_upsert: User_Key;
}
```
### Using `UpsertMyProfileWithAvatar`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, upsertMyProfileWithAvatar, UpsertMyProfileWithAvatarVariables } from '@money-rank/dataconnect';

// The `UpsertMyProfileWithAvatar` mutation requires an argument of type `UpsertMyProfileWithAvatarVariables`:
const upsertMyProfileWithAvatarVars: UpsertMyProfileWithAvatarVariables = {
  preferredName: ..., 
  classGroup: ..., 
  avatarId: ..., 
};

// Call the `upsertMyProfileWithAvatar()` function to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await upsertMyProfileWithAvatar(upsertMyProfileWithAvatarVars);
// Variables can be defined inline as well.
const { data } = await upsertMyProfileWithAvatar({ preferredName: ..., classGroup: ..., avatarId: ..., });

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await upsertMyProfileWithAvatar(dataConnect, upsertMyProfileWithAvatarVars);

console.log(data.user_upsert);

// Or, you can use the `Promise` API.
upsertMyProfileWithAvatar(upsertMyProfileWithAvatarVars).then((response) => {
  const data = response.data;
  console.log(data.user_upsert);
});
```

### Using `UpsertMyProfileWithAvatar`'s `MutationRef` function

```typescript
import { getDataConnect, executeMutation } from 'firebase/data-connect';
import { connectorConfig, upsertMyProfileWithAvatarRef, UpsertMyProfileWithAvatarVariables } from '@money-rank/dataconnect';

// The `UpsertMyProfileWithAvatar` mutation requires an argument of type `UpsertMyProfileWithAvatarVariables`:
const upsertMyProfileWithAvatarVars: UpsertMyProfileWithAvatarVariables = {
  preferredName: ..., 
  classGroup: ..., 
  avatarId: ..., 
};

// Call the `upsertMyProfileWithAvatarRef()` function to get a reference to the mutation.
const ref = upsertMyProfileWithAvatarRef(upsertMyProfileWithAvatarVars);
// Variables can be defined inline as well.
const ref = upsertMyProfileWithAvatarRef({ preferredName: ..., classGroup: ..., avatarId: ..., });

// You can also pass in a `DataConnect` instance to the `MutationRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = upsertMyProfileWithAvatarRef(dataConnect, upsertMyProfileWithAvatarVars);

// Call `executeMutation()` on the reference to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeMutation(ref);

console.log(data.user_upsert);

// Or, you can use the `Promise` API.
executeMutation(ref).then((response) => {
  const data = response.data;
  console.log(data.user_upsert);
});
```

## CreateLearningModuleVersionEditorial
You can execute the `CreateLearningModuleVersionEditorial` mutation using the following action shortcut function, or by calling `executeMutation()` after calling the following `MutationRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
createLearningModuleVersionEditorial(vars: CreateLearningModuleVersionEditorialVariables): MutationPromise<CreateLearningModuleVersionEditorialData, CreateLearningModuleVersionEditorialVariables>;

interface CreateLearningModuleVersionEditorialRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (vars: CreateLearningModuleVersionEditorialVariables): MutationRef<CreateLearningModuleVersionEditorialData, CreateLearningModuleVersionEditorialVariables>;
}
export const createLearningModuleVersionEditorialRef: CreateLearningModuleVersionEditorialRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `MutationRef` function.
```typescript
createLearningModuleVersionEditorial(dc: DataConnect, vars: CreateLearningModuleVersionEditorialVariables): MutationPromise<CreateLearningModuleVersionEditorialData, CreateLearningModuleVersionEditorialVariables>;

interface CreateLearningModuleVersionEditorialRef {
  ...
  (dc: DataConnect, vars: CreateLearningModuleVersionEditorialVariables): MutationRef<CreateLearningModuleVersionEditorialData, CreateLearningModuleVersionEditorialVariables>;
}
export const createLearningModuleVersionEditorialRef: CreateLearningModuleVersionEditorialRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the createLearningModuleVersionEditorialRef:
```typescript
const name = createLearningModuleVersionEditorialRef.operationName;
console.log(name);
```

### Variables
The `CreateLearningModuleVersionEditorial` mutation requires an argument of type `CreateLearningModuleVersionEditorialVariables`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:

```typescript
export interface CreateLearningModuleVersionEditorialVariables {
  versionId: UUIDString;
  moduleKey: string;
  phaseNumber: number;
  version: number;
  status: EditorialStatus;
  publicationKey?: string | null;
  title: string;
  changeSummary: string;
  payload: unknown;
  actorUid: string;
  publishedByUid?: string | null;
  publishedAt?: TimestampString | null;
}
```
### Return Type
Recall that executing the `CreateLearningModuleVersionEditorial` mutation returns a `MutationPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `CreateLearningModuleVersionEditorialData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface CreateLearningModuleVersionEditorialData {
  learningModuleVersion_insert: LearningModuleVersion_Key;
  editorialAuditLog_insert: EditorialAuditLog_Key;
}
```
### Using `CreateLearningModuleVersionEditorial`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, createLearningModuleVersionEditorial, CreateLearningModuleVersionEditorialVariables } from '@money-rank/dataconnect';

// The `CreateLearningModuleVersionEditorial` mutation requires an argument of type `CreateLearningModuleVersionEditorialVariables`:
const createLearningModuleVersionEditorialVars: CreateLearningModuleVersionEditorialVariables = {
  versionId: ..., 
  moduleKey: ..., 
  phaseNumber: ..., 
  version: ..., 
  status: ..., 
  publicationKey: ..., // optional
  title: ..., 
  changeSummary: ..., 
  payload: ..., 
  actorUid: ..., 
  publishedByUid: ..., // optional
  publishedAt: ..., // optional
};

// Call the `createLearningModuleVersionEditorial()` function to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await createLearningModuleVersionEditorial(createLearningModuleVersionEditorialVars);
// Variables can be defined inline as well.
const { data } = await createLearningModuleVersionEditorial({ versionId: ..., moduleKey: ..., phaseNumber: ..., version: ..., status: ..., publicationKey: ..., title: ..., changeSummary: ..., payload: ..., actorUid: ..., publishedByUid: ..., publishedAt: ..., });

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await createLearningModuleVersionEditorial(dataConnect, createLearningModuleVersionEditorialVars);

console.log(data.learningModuleVersion_insert);
console.log(data.editorialAuditLog_insert);

// Or, you can use the `Promise` API.
createLearningModuleVersionEditorial(createLearningModuleVersionEditorialVars).then((response) => {
  const data = response.data;
  console.log(data.learningModuleVersion_insert);
  console.log(data.editorialAuditLog_insert);
});
```

### Using `CreateLearningModuleVersionEditorial`'s `MutationRef` function

```typescript
import { getDataConnect, executeMutation } from 'firebase/data-connect';
import { connectorConfig, createLearningModuleVersionEditorialRef, CreateLearningModuleVersionEditorialVariables } from '@money-rank/dataconnect';

// The `CreateLearningModuleVersionEditorial` mutation requires an argument of type `CreateLearningModuleVersionEditorialVariables`:
const createLearningModuleVersionEditorialVars: CreateLearningModuleVersionEditorialVariables = {
  versionId: ..., 
  moduleKey: ..., 
  phaseNumber: ..., 
  version: ..., 
  status: ..., 
  publicationKey: ..., // optional
  title: ..., 
  changeSummary: ..., 
  payload: ..., 
  actorUid: ..., 
  publishedByUid: ..., // optional
  publishedAt: ..., // optional
};

// Call the `createLearningModuleVersionEditorialRef()` function to get a reference to the mutation.
const ref = createLearningModuleVersionEditorialRef(createLearningModuleVersionEditorialVars);
// Variables can be defined inline as well.
const ref = createLearningModuleVersionEditorialRef({ versionId: ..., moduleKey: ..., phaseNumber: ..., version: ..., status: ..., publicationKey: ..., title: ..., changeSummary: ..., payload: ..., actorUid: ..., publishedByUid: ..., publishedAt: ..., });

// You can also pass in a `DataConnect` instance to the `MutationRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = createLearningModuleVersionEditorialRef(dataConnect, createLearningModuleVersionEditorialVars);

// Call `executeMutation()` on the reference to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeMutation(ref);

console.log(data.learningModuleVersion_insert);
console.log(data.editorialAuditLog_insert);

// Or, you can use the `Promise` API.
executeMutation(ref).then((response) => {
  const data = response.data;
  console.log(data.learningModuleVersion_insert);
  console.log(data.editorialAuditLog_insert);
});
```

## CreateActivityDefinitionVersionEditorial
You can execute the `CreateActivityDefinitionVersionEditorial` mutation using the following action shortcut function, or by calling `executeMutation()` after calling the following `MutationRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
createActivityDefinitionVersionEditorial(vars: CreateActivityDefinitionVersionEditorialVariables): MutationPromise<CreateActivityDefinitionVersionEditorialData, CreateActivityDefinitionVersionEditorialVariables>;

interface CreateActivityDefinitionVersionEditorialRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (vars: CreateActivityDefinitionVersionEditorialVariables): MutationRef<CreateActivityDefinitionVersionEditorialData, CreateActivityDefinitionVersionEditorialVariables>;
}
export const createActivityDefinitionVersionEditorialRef: CreateActivityDefinitionVersionEditorialRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `MutationRef` function.
```typescript
createActivityDefinitionVersionEditorial(dc: DataConnect, vars: CreateActivityDefinitionVersionEditorialVariables): MutationPromise<CreateActivityDefinitionVersionEditorialData, CreateActivityDefinitionVersionEditorialVariables>;

interface CreateActivityDefinitionVersionEditorialRef {
  ...
  (dc: DataConnect, vars: CreateActivityDefinitionVersionEditorialVariables): MutationRef<CreateActivityDefinitionVersionEditorialData, CreateActivityDefinitionVersionEditorialVariables>;
}
export const createActivityDefinitionVersionEditorialRef: CreateActivityDefinitionVersionEditorialRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the createActivityDefinitionVersionEditorialRef:
```typescript
const name = createActivityDefinitionVersionEditorialRef.operationName;
console.log(name);
```

### Variables
The `CreateActivityDefinitionVersionEditorial` mutation requires an argument of type `CreateActivityDefinitionVersionEditorialVariables`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:

```typescript
export interface CreateActivityDefinitionVersionEditorialVariables {
  versionId: UUIDString;
  activityKey: string;
  phaseNumber: number;
  version: number;
  status: EditorialStatus;
  publicationKey?: string | null;
  title: string;
  changeSummary: string;
  payload: unknown;
  actorUid: string;
  publishedByUid?: string | null;
  publishedAt?: TimestampString | null;
}
```
### Return Type
Recall that executing the `CreateActivityDefinitionVersionEditorial` mutation returns a `MutationPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `CreateActivityDefinitionVersionEditorialData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface CreateActivityDefinitionVersionEditorialData {
  activityDefinitionVersion_insert: ActivityDefinitionVersion_Key;
  editorialAuditLog_insert: EditorialAuditLog_Key;
}
```
### Using `CreateActivityDefinitionVersionEditorial`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, createActivityDefinitionVersionEditorial, CreateActivityDefinitionVersionEditorialVariables } from '@money-rank/dataconnect';

// The `CreateActivityDefinitionVersionEditorial` mutation requires an argument of type `CreateActivityDefinitionVersionEditorialVariables`:
const createActivityDefinitionVersionEditorialVars: CreateActivityDefinitionVersionEditorialVariables = {
  versionId: ..., 
  activityKey: ..., 
  phaseNumber: ..., 
  version: ..., 
  status: ..., 
  publicationKey: ..., // optional
  title: ..., 
  changeSummary: ..., 
  payload: ..., 
  actorUid: ..., 
  publishedByUid: ..., // optional
  publishedAt: ..., // optional
};

// Call the `createActivityDefinitionVersionEditorial()` function to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await createActivityDefinitionVersionEditorial(createActivityDefinitionVersionEditorialVars);
// Variables can be defined inline as well.
const { data } = await createActivityDefinitionVersionEditorial({ versionId: ..., activityKey: ..., phaseNumber: ..., version: ..., status: ..., publicationKey: ..., title: ..., changeSummary: ..., payload: ..., actorUid: ..., publishedByUid: ..., publishedAt: ..., });

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await createActivityDefinitionVersionEditorial(dataConnect, createActivityDefinitionVersionEditorialVars);

console.log(data.activityDefinitionVersion_insert);
console.log(data.editorialAuditLog_insert);

// Or, you can use the `Promise` API.
createActivityDefinitionVersionEditorial(createActivityDefinitionVersionEditorialVars).then((response) => {
  const data = response.data;
  console.log(data.activityDefinitionVersion_insert);
  console.log(data.editorialAuditLog_insert);
});
```

### Using `CreateActivityDefinitionVersionEditorial`'s `MutationRef` function

```typescript
import { getDataConnect, executeMutation } from 'firebase/data-connect';
import { connectorConfig, createActivityDefinitionVersionEditorialRef, CreateActivityDefinitionVersionEditorialVariables } from '@money-rank/dataconnect';

// The `CreateActivityDefinitionVersionEditorial` mutation requires an argument of type `CreateActivityDefinitionVersionEditorialVariables`:
const createActivityDefinitionVersionEditorialVars: CreateActivityDefinitionVersionEditorialVariables = {
  versionId: ..., 
  activityKey: ..., 
  phaseNumber: ..., 
  version: ..., 
  status: ..., 
  publicationKey: ..., // optional
  title: ..., 
  changeSummary: ..., 
  payload: ..., 
  actorUid: ..., 
  publishedByUid: ..., // optional
  publishedAt: ..., // optional
};

// Call the `createActivityDefinitionVersionEditorialRef()` function to get a reference to the mutation.
const ref = createActivityDefinitionVersionEditorialRef(createActivityDefinitionVersionEditorialVars);
// Variables can be defined inline as well.
const ref = createActivityDefinitionVersionEditorialRef({ versionId: ..., activityKey: ..., phaseNumber: ..., version: ..., status: ..., publicationKey: ..., title: ..., changeSummary: ..., payload: ..., actorUid: ..., publishedByUid: ..., publishedAt: ..., });

// You can also pass in a `DataConnect` instance to the `MutationRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = createActivityDefinitionVersionEditorialRef(dataConnect, createActivityDefinitionVersionEditorialVars);

// Call `executeMutation()` on the reference to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeMutation(ref);

console.log(data.activityDefinitionVersion_insert);
console.log(data.editorialAuditLog_insert);

// Or, you can use the `Promise` API.
executeMutation(ref).then((response) => {
  const data = response.data;
  console.log(data.activityDefinitionVersion_insert);
  console.log(data.editorialAuditLog_insert);
});
```

## UpsertLearningModuleSeed
You can execute the `UpsertLearningModuleSeed` mutation using the following action shortcut function, or by calling `executeMutation()` after calling the following `MutationRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
upsertLearningModuleSeed(vars: UpsertLearningModuleSeedVariables): MutationPromise<UpsertLearningModuleSeedData, UpsertLearningModuleSeedVariables>;

interface UpsertLearningModuleSeedRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (vars: UpsertLearningModuleSeedVariables): MutationRef<UpsertLearningModuleSeedData, UpsertLearningModuleSeedVariables>;
}
export const upsertLearningModuleSeedRef: UpsertLearningModuleSeedRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `MutationRef` function.
```typescript
upsertLearningModuleSeed(dc: DataConnect, vars: UpsertLearningModuleSeedVariables): MutationPromise<UpsertLearningModuleSeedData, UpsertLearningModuleSeedVariables>;

interface UpsertLearningModuleSeedRef {
  ...
  (dc: DataConnect, vars: UpsertLearningModuleSeedVariables): MutationRef<UpsertLearningModuleSeedData, UpsertLearningModuleSeedVariables>;
}
export const upsertLearningModuleSeedRef: UpsertLearningModuleSeedRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the upsertLearningModuleSeedRef:
```typescript
const name = upsertLearningModuleSeedRef.operationName;
console.log(name);
```

### Variables
The `UpsertLearningModuleSeed` mutation requires an argument of type `UpsertLearningModuleSeedVariables`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:

```typescript
export interface UpsertLearningModuleSeedVariables {
  versionId: UUIDString;
  auditId: UUIDString;
  moduleKey: string;
  phaseNumber: number;
  title: string;
  payload: unknown;
  publishedAt: TimestampString;
}
```
### Return Type
Recall that executing the `UpsertLearningModuleSeed` mutation returns a `MutationPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `UpsertLearningModuleSeedData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface UpsertLearningModuleSeedData {
  learningModuleVersion_upsert: LearningModuleVersion_Key;
  editorialAuditLog_upsert: EditorialAuditLog_Key;
}
```
### Using `UpsertLearningModuleSeed`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, upsertLearningModuleSeed, UpsertLearningModuleSeedVariables } from '@money-rank/dataconnect';

// The `UpsertLearningModuleSeed` mutation requires an argument of type `UpsertLearningModuleSeedVariables`:
const upsertLearningModuleSeedVars: UpsertLearningModuleSeedVariables = {
  versionId: ..., 
  auditId: ..., 
  moduleKey: ..., 
  phaseNumber: ..., 
  title: ..., 
  payload: ..., 
  publishedAt: ..., 
};

// Call the `upsertLearningModuleSeed()` function to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await upsertLearningModuleSeed(upsertLearningModuleSeedVars);
// Variables can be defined inline as well.
const { data } = await upsertLearningModuleSeed({ versionId: ..., auditId: ..., moduleKey: ..., phaseNumber: ..., title: ..., payload: ..., publishedAt: ..., });

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await upsertLearningModuleSeed(dataConnect, upsertLearningModuleSeedVars);

console.log(data.learningModuleVersion_upsert);
console.log(data.editorialAuditLog_upsert);

// Or, you can use the `Promise` API.
upsertLearningModuleSeed(upsertLearningModuleSeedVars).then((response) => {
  const data = response.data;
  console.log(data.learningModuleVersion_upsert);
  console.log(data.editorialAuditLog_upsert);
});
```

### Using `UpsertLearningModuleSeed`'s `MutationRef` function

```typescript
import { getDataConnect, executeMutation } from 'firebase/data-connect';
import { connectorConfig, upsertLearningModuleSeedRef, UpsertLearningModuleSeedVariables } from '@money-rank/dataconnect';

// The `UpsertLearningModuleSeed` mutation requires an argument of type `UpsertLearningModuleSeedVariables`:
const upsertLearningModuleSeedVars: UpsertLearningModuleSeedVariables = {
  versionId: ..., 
  auditId: ..., 
  moduleKey: ..., 
  phaseNumber: ..., 
  title: ..., 
  payload: ..., 
  publishedAt: ..., 
};

// Call the `upsertLearningModuleSeedRef()` function to get a reference to the mutation.
const ref = upsertLearningModuleSeedRef(upsertLearningModuleSeedVars);
// Variables can be defined inline as well.
const ref = upsertLearningModuleSeedRef({ versionId: ..., auditId: ..., moduleKey: ..., phaseNumber: ..., title: ..., payload: ..., publishedAt: ..., });

// You can also pass in a `DataConnect` instance to the `MutationRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = upsertLearningModuleSeedRef(dataConnect, upsertLearningModuleSeedVars);

// Call `executeMutation()` on the reference to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeMutation(ref);

console.log(data.learningModuleVersion_upsert);
console.log(data.editorialAuditLog_upsert);

// Or, you can use the `Promise` API.
executeMutation(ref).then((response) => {
  const data = response.data;
  console.log(data.learningModuleVersion_upsert);
  console.log(data.editorialAuditLog_upsert);
});
```

## UpsertActivityDefinitionSeed
You can execute the `UpsertActivityDefinitionSeed` mutation using the following action shortcut function, or by calling `executeMutation()` after calling the following `MutationRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
upsertActivityDefinitionSeed(vars: UpsertActivityDefinitionSeedVariables): MutationPromise<UpsertActivityDefinitionSeedData, UpsertActivityDefinitionSeedVariables>;

interface UpsertActivityDefinitionSeedRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (vars: UpsertActivityDefinitionSeedVariables): MutationRef<UpsertActivityDefinitionSeedData, UpsertActivityDefinitionSeedVariables>;
}
export const upsertActivityDefinitionSeedRef: UpsertActivityDefinitionSeedRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `MutationRef` function.
```typescript
upsertActivityDefinitionSeed(dc: DataConnect, vars: UpsertActivityDefinitionSeedVariables): MutationPromise<UpsertActivityDefinitionSeedData, UpsertActivityDefinitionSeedVariables>;

interface UpsertActivityDefinitionSeedRef {
  ...
  (dc: DataConnect, vars: UpsertActivityDefinitionSeedVariables): MutationRef<UpsertActivityDefinitionSeedData, UpsertActivityDefinitionSeedVariables>;
}
export const upsertActivityDefinitionSeedRef: UpsertActivityDefinitionSeedRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the upsertActivityDefinitionSeedRef:
```typescript
const name = upsertActivityDefinitionSeedRef.operationName;
console.log(name);
```

### Variables
The `UpsertActivityDefinitionSeed` mutation requires an argument of type `UpsertActivityDefinitionSeedVariables`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:

```typescript
export interface UpsertActivityDefinitionSeedVariables {
  versionId: UUIDString;
  auditId: UUIDString;
  activityKey: string;
  phaseNumber: number;
  title: string;
  payload: unknown;
  publishedAt: TimestampString;
}
```
### Return Type
Recall that executing the `UpsertActivityDefinitionSeed` mutation returns a `MutationPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `UpsertActivityDefinitionSeedData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface UpsertActivityDefinitionSeedData {
  activityDefinitionVersion_upsert: ActivityDefinitionVersion_Key;
  editorialAuditLog_upsert: EditorialAuditLog_Key;
}
```
### Using `UpsertActivityDefinitionSeed`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, upsertActivityDefinitionSeed, UpsertActivityDefinitionSeedVariables } from '@money-rank/dataconnect';

// The `UpsertActivityDefinitionSeed` mutation requires an argument of type `UpsertActivityDefinitionSeedVariables`:
const upsertActivityDefinitionSeedVars: UpsertActivityDefinitionSeedVariables = {
  versionId: ..., 
  auditId: ..., 
  activityKey: ..., 
  phaseNumber: ..., 
  title: ..., 
  payload: ..., 
  publishedAt: ..., 
};

// Call the `upsertActivityDefinitionSeed()` function to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await upsertActivityDefinitionSeed(upsertActivityDefinitionSeedVars);
// Variables can be defined inline as well.
const { data } = await upsertActivityDefinitionSeed({ versionId: ..., auditId: ..., activityKey: ..., phaseNumber: ..., title: ..., payload: ..., publishedAt: ..., });

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await upsertActivityDefinitionSeed(dataConnect, upsertActivityDefinitionSeedVars);

console.log(data.activityDefinitionVersion_upsert);
console.log(data.editorialAuditLog_upsert);

// Or, you can use the `Promise` API.
upsertActivityDefinitionSeed(upsertActivityDefinitionSeedVars).then((response) => {
  const data = response.data;
  console.log(data.activityDefinitionVersion_upsert);
  console.log(data.editorialAuditLog_upsert);
});
```

### Using `UpsertActivityDefinitionSeed`'s `MutationRef` function

```typescript
import { getDataConnect, executeMutation } from 'firebase/data-connect';
import { connectorConfig, upsertActivityDefinitionSeedRef, UpsertActivityDefinitionSeedVariables } from '@money-rank/dataconnect';

// The `UpsertActivityDefinitionSeed` mutation requires an argument of type `UpsertActivityDefinitionSeedVariables`:
const upsertActivityDefinitionSeedVars: UpsertActivityDefinitionSeedVariables = {
  versionId: ..., 
  auditId: ..., 
  activityKey: ..., 
  phaseNumber: ..., 
  title: ..., 
  payload: ..., 
  publishedAt: ..., 
};

// Call the `upsertActivityDefinitionSeedRef()` function to get a reference to the mutation.
const ref = upsertActivityDefinitionSeedRef(upsertActivityDefinitionSeedVars);
// Variables can be defined inline as well.
const ref = upsertActivityDefinitionSeedRef({ versionId: ..., auditId: ..., activityKey: ..., phaseNumber: ..., title: ..., payload: ..., publishedAt: ..., });

// You can also pass in a `DataConnect` instance to the `MutationRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = upsertActivityDefinitionSeedRef(dataConnect, upsertActivityDefinitionSeedVars);

// Call `executeMutation()` on the reference to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeMutation(ref);

console.log(data.activityDefinitionVersion_upsert);
console.log(data.editorialAuditLog_upsert);

// Or, you can use the `Promise` API.
executeMutation(ref).then((response) => {
  const data = response.data;
  console.log(data.activityDefinitionVersion_upsert);
  console.log(data.editorialAuditLog_upsert);
});
```

## UpdateLearningModuleDraftEditorial
You can execute the `UpdateLearningModuleDraftEditorial` mutation using the following action shortcut function, or by calling `executeMutation()` after calling the following `MutationRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
updateLearningModuleDraftEditorial(vars: UpdateLearningModuleDraftEditorialVariables): MutationPromise<UpdateLearningModuleDraftEditorialData, UpdateLearningModuleDraftEditorialVariables>;

interface UpdateLearningModuleDraftEditorialRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (vars: UpdateLearningModuleDraftEditorialVariables): MutationRef<UpdateLearningModuleDraftEditorialData, UpdateLearningModuleDraftEditorialVariables>;
}
export const updateLearningModuleDraftEditorialRef: UpdateLearningModuleDraftEditorialRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `MutationRef` function.
```typescript
updateLearningModuleDraftEditorial(dc: DataConnect, vars: UpdateLearningModuleDraftEditorialVariables): MutationPromise<UpdateLearningModuleDraftEditorialData, UpdateLearningModuleDraftEditorialVariables>;

interface UpdateLearningModuleDraftEditorialRef {
  ...
  (dc: DataConnect, vars: UpdateLearningModuleDraftEditorialVariables): MutationRef<UpdateLearningModuleDraftEditorialData, UpdateLearningModuleDraftEditorialVariables>;
}
export const updateLearningModuleDraftEditorialRef: UpdateLearningModuleDraftEditorialRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the updateLearningModuleDraftEditorialRef:
```typescript
const name = updateLearningModuleDraftEditorialRef.operationName;
console.log(name);
```

### Variables
The `UpdateLearningModuleDraftEditorial` mutation requires an argument of type `UpdateLearningModuleDraftEditorialVariables`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:

```typescript
export interface UpdateLearningModuleDraftEditorialVariables {
  versionId: UUIDString;
  title: string;
  changeSummary: string;
  payload: unknown;
  actorUid: string;
}
```
### Return Type
Recall that executing the `UpdateLearningModuleDraftEditorial` mutation returns a `MutationPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `UpdateLearningModuleDraftEditorialData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface UpdateLearningModuleDraftEditorialData {
  updatedCount?: number | null;
}
```
### Using `UpdateLearningModuleDraftEditorial`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, updateLearningModuleDraftEditorial, UpdateLearningModuleDraftEditorialVariables } from '@money-rank/dataconnect';

// The `UpdateLearningModuleDraftEditorial` mutation requires an argument of type `UpdateLearningModuleDraftEditorialVariables`:
const updateLearningModuleDraftEditorialVars: UpdateLearningModuleDraftEditorialVariables = {
  versionId: ..., 
  title: ..., 
  changeSummary: ..., 
  payload: ..., 
  actorUid: ..., 
};

// Call the `updateLearningModuleDraftEditorial()` function to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await updateLearningModuleDraftEditorial(updateLearningModuleDraftEditorialVars);
// Variables can be defined inline as well.
const { data } = await updateLearningModuleDraftEditorial({ versionId: ..., title: ..., changeSummary: ..., payload: ..., actorUid: ..., });

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await updateLearningModuleDraftEditorial(dataConnect, updateLearningModuleDraftEditorialVars);

console.log(data.updatedCount);

// Or, you can use the `Promise` API.
updateLearningModuleDraftEditorial(updateLearningModuleDraftEditorialVars).then((response) => {
  const data = response.data;
  console.log(data.updatedCount);
});
```

### Using `UpdateLearningModuleDraftEditorial`'s `MutationRef` function

```typescript
import { getDataConnect, executeMutation } from 'firebase/data-connect';
import { connectorConfig, updateLearningModuleDraftEditorialRef, UpdateLearningModuleDraftEditorialVariables } from '@money-rank/dataconnect';

// The `UpdateLearningModuleDraftEditorial` mutation requires an argument of type `UpdateLearningModuleDraftEditorialVariables`:
const updateLearningModuleDraftEditorialVars: UpdateLearningModuleDraftEditorialVariables = {
  versionId: ..., 
  title: ..., 
  changeSummary: ..., 
  payload: ..., 
  actorUid: ..., 
};

// Call the `updateLearningModuleDraftEditorialRef()` function to get a reference to the mutation.
const ref = updateLearningModuleDraftEditorialRef(updateLearningModuleDraftEditorialVars);
// Variables can be defined inline as well.
const ref = updateLearningModuleDraftEditorialRef({ versionId: ..., title: ..., changeSummary: ..., payload: ..., actorUid: ..., });

// You can also pass in a `DataConnect` instance to the `MutationRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = updateLearningModuleDraftEditorialRef(dataConnect, updateLearningModuleDraftEditorialVars);

// Call `executeMutation()` on the reference to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeMutation(ref);

console.log(data.updatedCount);

// Or, you can use the `Promise` API.
executeMutation(ref).then((response) => {
  const data = response.data;
  console.log(data.updatedCount);
});
```

## UpdateActivityDefinitionDraftEditorial
You can execute the `UpdateActivityDefinitionDraftEditorial` mutation using the following action shortcut function, or by calling `executeMutation()` after calling the following `MutationRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
updateActivityDefinitionDraftEditorial(vars: UpdateActivityDefinitionDraftEditorialVariables): MutationPromise<UpdateActivityDefinitionDraftEditorialData, UpdateActivityDefinitionDraftEditorialVariables>;

interface UpdateActivityDefinitionDraftEditorialRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (vars: UpdateActivityDefinitionDraftEditorialVariables): MutationRef<UpdateActivityDefinitionDraftEditorialData, UpdateActivityDefinitionDraftEditorialVariables>;
}
export const updateActivityDefinitionDraftEditorialRef: UpdateActivityDefinitionDraftEditorialRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `MutationRef` function.
```typescript
updateActivityDefinitionDraftEditorial(dc: DataConnect, vars: UpdateActivityDefinitionDraftEditorialVariables): MutationPromise<UpdateActivityDefinitionDraftEditorialData, UpdateActivityDefinitionDraftEditorialVariables>;

interface UpdateActivityDefinitionDraftEditorialRef {
  ...
  (dc: DataConnect, vars: UpdateActivityDefinitionDraftEditorialVariables): MutationRef<UpdateActivityDefinitionDraftEditorialData, UpdateActivityDefinitionDraftEditorialVariables>;
}
export const updateActivityDefinitionDraftEditorialRef: UpdateActivityDefinitionDraftEditorialRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the updateActivityDefinitionDraftEditorialRef:
```typescript
const name = updateActivityDefinitionDraftEditorialRef.operationName;
console.log(name);
```

### Variables
The `UpdateActivityDefinitionDraftEditorial` mutation requires an argument of type `UpdateActivityDefinitionDraftEditorialVariables`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:

```typescript
export interface UpdateActivityDefinitionDraftEditorialVariables {
  versionId: UUIDString;
  title: string;
  changeSummary: string;
  payload: unknown;
  actorUid: string;
}
```
### Return Type
Recall that executing the `UpdateActivityDefinitionDraftEditorial` mutation returns a `MutationPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `UpdateActivityDefinitionDraftEditorialData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface UpdateActivityDefinitionDraftEditorialData {
  updatedCount?: number | null;
}
```
### Using `UpdateActivityDefinitionDraftEditorial`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, updateActivityDefinitionDraftEditorial, UpdateActivityDefinitionDraftEditorialVariables } from '@money-rank/dataconnect';

// The `UpdateActivityDefinitionDraftEditorial` mutation requires an argument of type `UpdateActivityDefinitionDraftEditorialVariables`:
const updateActivityDefinitionDraftEditorialVars: UpdateActivityDefinitionDraftEditorialVariables = {
  versionId: ..., 
  title: ..., 
  changeSummary: ..., 
  payload: ..., 
  actorUid: ..., 
};

// Call the `updateActivityDefinitionDraftEditorial()` function to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await updateActivityDefinitionDraftEditorial(updateActivityDefinitionDraftEditorialVars);
// Variables can be defined inline as well.
const { data } = await updateActivityDefinitionDraftEditorial({ versionId: ..., title: ..., changeSummary: ..., payload: ..., actorUid: ..., });

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await updateActivityDefinitionDraftEditorial(dataConnect, updateActivityDefinitionDraftEditorialVars);

console.log(data.updatedCount);

// Or, you can use the `Promise` API.
updateActivityDefinitionDraftEditorial(updateActivityDefinitionDraftEditorialVars).then((response) => {
  const data = response.data;
  console.log(data.updatedCount);
});
```

### Using `UpdateActivityDefinitionDraftEditorial`'s `MutationRef` function

```typescript
import { getDataConnect, executeMutation } from 'firebase/data-connect';
import { connectorConfig, updateActivityDefinitionDraftEditorialRef, UpdateActivityDefinitionDraftEditorialVariables } from '@money-rank/dataconnect';

// The `UpdateActivityDefinitionDraftEditorial` mutation requires an argument of type `UpdateActivityDefinitionDraftEditorialVariables`:
const updateActivityDefinitionDraftEditorialVars: UpdateActivityDefinitionDraftEditorialVariables = {
  versionId: ..., 
  title: ..., 
  changeSummary: ..., 
  payload: ..., 
  actorUid: ..., 
};

// Call the `updateActivityDefinitionDraftEditorialRef()` function to get a reference to the mutation.
const ref = updateActivityDefinitionDraftEditorialRef(updateActivityDefinitionDraftEditorialVars);
// Variables can be defined inline as well.
const ref = updateActivityDefinitionDraftEditorialRef({ versionId: ..., title: ..., changeSummary: ..., payload: ..., actorUid: ..., });

// You can also pass in a `DataConnect` instance to the `MutationRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = updateActivityDefinitionDraftEditorialRef(dataConnect, updateActivityDefinitionDraftEditorialVars);

// Call `executeMutation()` on the reference to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeMutation(ref);

console.log(data.updatedCount);

// Or, you can use the `Promise` API.
executeMutation(ref).then((response) => {
  const data = response.data;
  console.log(data.updatedCount);
});
```

## SubmitLearningModuleForReviewEditorial
You can execute the `SubmitLearningModuleForReviewEditorial` mutation using the following action shortcut function, or by calling `executeMutation()` after calling the following `MutationRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
submitLearningModuleForReviewEditorial(vars: SubmitLearningModuleForReviewEditorialVariables): MutationPromise<SubmitLearningModuleForReviewEditorialData, SubmitLearningModuleForReviewEditorialVariables>;

interface SubmitLearningModuleForReviewEditorialRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (vars: SubmitLearningModuleForReviewEditorialVariables): MutationRef<SubmitLearningModuleForReviewEditorialData, SubmitLearningModuleForReviewEditorialVariables>;
}
export const submitLearningModuleForReviewEditorialRef: SubmitLearningModuleForReviewEditorialRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `MutationRef` function.
```typescript
submitLearningModuleForReviewEditorial(dc: DataConnect, vars: SubmitLearningModuleForReviewEditorialVariables): MutationPromise<SubmitLearningModuleForReviewEditorialData, SubmitLearningModuleForReviewEditorialVariables>;

interface SubmitLearningModuleForReviewEditorialRef {
  ...
  (dc: DataConnect, vars: SubmitLearningModuleForReviewEditorialVariables): MutationRef<SubmitLearningModuleForReviewEditorialData, SubmitLearningModuleForReviewEditorialVariables>;
}
export const submitLearningModuleForReviewEditorialRef: SubmitLearningModuleForReviewEditorialRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the submitLearningModuleForReviewEditorialRef:
```typescript
const name = submitLearningModuleForReviewEditorialRef.operationName;
console.log(name);
```

### Variables
The `SubmitLearningModuleForReviewEditorial` mutation requires an argument of type `SubmitLearningModuleForReviewEditorialVariables`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:

```typescript
export interface SubmitLearningModuleForReviewEditorialVariables {
  versionId: UUIDString;
  actorUid: string;
}
```
### Return Type
Recall that executing the `SubmitLearningModuleForReviewEditorial` mutation returns a `MutationPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `SubmitLearningModuleForReviewEditorialData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface SubmitLearningModuleForReviewEditorialData {
  submittedCount?: number | null;
}
```
### Using `SubmitLearningModuleForReviewEditorial`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, submitLearningModuleForReviewEditorial, SubmitLearningModuleForReviewEditorialVariables } from '@money-rank/dataconnect';

// The `SubmitLearningModuleForReviewEditorial` mutation requires an argument of type `SubmitLearningModuleForReviewEditorialVariables`:
const submitLearningModuleForReviewEditorialVars: SubmitLearningModuleForReviewEditorialVariables = {
  versionId: ..., 
  actorUid: ..., 
};

// Call the `submitLearningModuleForReviewEditorial()` function to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await submitLearningModuleForReviewEditorial(submitLearningModuleForReviewEditorialVars);
// Variables can be defined inline as well.
const { data } = await submitLearningModuleForReviewEditorial({ versionId: ..., actorUid: ..., });

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await submitLearningModuleForReviewEditorial(dataConnect, submitLearningModuleForReviewEditorialVars);

console.log(data.submittedCount);

// Or, you can use the `Promise` API.
submitLearningModuleForReviewEditorial(submitLearningModuleForReviewEditorialVars).then((response) => {
  const data = response.data;
  console.log(data.submittedCount);
});
```

### Using `SubmitLearningModuleForReviewEditorial`'s `MutationRef` function

```typescript
import { getDataConnect, executeMutation } from 'firebase/data-connect';
import { connectorConfig, submitLearningModuleForReviewEditorialRef, SubmitLearningModuleForReviewEditorialVariables } from '@money-rank/dataconnect';

// The `SubmitLearningModuleForReviewEditorial` mutation requires an argument of type `SubmitLearningModuleForReviewEditorialVariables`:
const submitLearningModuleForReviewEditorialVars: SubmitLearningModuleForReviewEditorialVariables = {
  versionId: ..., 
  actorUid: ..., 
};

// Call the `submitLearningModuleForReviewEditorialRef()` function to get a reference to the mutation.
const ref = submitLearningModuleForReviewEditorialRef(submitLearningModuleForReviewEditorialVars);
// Variables can be defined inline as well.
const ref = submitLearningModuleForReviewEditorialRef({ versionId: ..., actorUid: ..., });

// You can also pass in a `DataConnect` instance to the `MutationRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = submitLearningModuleForReviewEditorialRef(dataConnect, submitLearningModuleForReviewEditorialVars);

// Call `executeMutation()` on the reference to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeMutation(ref);

console.log(data.submittedCount);

// Or, you can use the `Promise` API.
executeMutation(ref).then((response) => {
  const data = response.data;
  console.log(data.submittedCount);
});
```

## SubmitActivityDefinitionForReviewEditorial
You can execute the `SubmitActivityDefinitionForReviewEditorial` mutation using the following action shortcut function, or by calling `executeMutation()` after calling the following `MutationRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
submitActivityDefinitionForReviewEditorial(vars: SubmitActivityDefinitionForReviewEditorialVariables): MutationPromise<SubmitActivityDefinitionForReviewEditorialData, SubmitActivityDefinitionForReviewEditorialVariables>;

interface SubmitActivityDefinitionForReviewEditorialRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (vars: SubmitActivityDefinitionForReviewEditorialVariables): MutationRef<SubmitActivityDefinitionForReviewEditorialData, SubmitActivityDefinitionForReviewEditorialVariables>;
}
export const submitActivityDefinitionForReviewEditorialRef: SubmitActivityDefinitionForReviewEditorialRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `MutationRef` function.
```typescript
submitActivityDefinitionForReviewEditorial(dc: DataConnect, vars: SubmitActivityDefinitionForReviewEditorialVariables): MutationPromise<SubmitActivityDefinitionForReviewEditorialData, SubmitActivityDefinitionForReviewEditorialVariables>;

interface SubmitActivityDefinitionForReviewEditorialRef {
  ...
  (dc: DataConnect, vars: SubmitActivityDefinitionForReviewEditorialVariables): MutationRef<SubmitActivityDefinitionForReviewEditorialData, SubmitActivityDefinitionForReviewEditorialVariables>;
}
export const submitActivityDefinitionForReviewEditorialRef: SubmitActivityDefinitionForReviewEditorialRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the submitActivityDefinitionForReviewEditorialRef:
```typescript
const name = submitActivityDefinitionForReviewEditorialRef.operationName;
console.log(name);
```

### Variables
The `SubmitActivityDefinitionForReviewEditorial` mutation requires an argument of type `SubmitActivityDefinitionForReviewEditorialVariables`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:

```typescript
export interface SubmitActivityDefinitionForReviewEditorialVariables {
  versionId: UUIDString;
  actorUid: string;
}
```
### Return Type
Recall that executing the `SubmitActivityDefinitionForReviewEditorial` mutation returns a `MutationPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `SubmitActivityDefinitionForReviewEditorialData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface SubmitActivityDefinitionForReviewEditorialData {
  submittedCount?: number | null;
}
```
### Using `SubmitActivityDefinitionForReviewEditorial`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, submitActivityDefinitionForReviewEditorial, SubmitActivityDefinitionForReviewEditorialVariables } from '@money-rank/dataconnect';

// The `SubmitActivityDefinitionForReviewEditorial` mutation requires an argument of type `SubmitActivityDefinitionForReviewEditorialVariables`:
const submitActivityDefinitionForReviewEditorialVars: SubmitActivityDefinitionForReviewEditorialVariables = {
  versionId: ..., 
  actorUid: ..., 
};

// Call the `submitActivityDefinitionForReviewEditorial()` function to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await submitActivityDefinitionForReviewEditorial(submitActivityDefinitionForReviewEditorialVars);
// Variables can be defined inline as well.
const { data } = await submitActivityDefinitionForReviewEditorial({ versionId: ..., actorUid: ..., });

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await submitActivityDefinitionForReviewEditorial(dataConnect, submitActivityDefinitionForReviewEditorialVars);

console.log(data.submittedCount);

// Or, you can use the `Promise` API.
submitActivityDefinitionForReviewEditorial(submitActivityDefinitionForReviewEditorialVars).then((response) => {
  const data = response.data;
  console.log(data.submittedCount);
});
```

### Using `SubmitActivityDefinitionForReviewEditorial`'s `MutationRef` function

```typescript
import { getDataConnect, executeMutation } from 'firebase/data-connect';
import { connectorConfig, submitActivityDefinitionForReviewEditorialRef, SubmitActivityDefinitionForReviewEditorialVariables } from '@money-rank/dataconnect';

// The `SubmitActivityDefinitionForReviewEditorial` mutation requires an argument of type `SubmitActivityDefinitionForReviewEditorialVariables`:
const submitActivityDefinitionForReviewEditorialVars: SubmitActivityDefinitionForReviewEditorialVariables = {
  versionId: ..., 
  actorUid: ..., 
};

// Call the `submitActivityDefinitionForReviewEditorialRef()` function to get a reference to the mutation.
const ref = submitActivityDefinitionForReviewEditorialRef(submitActivityDefinitionForReviewEditorialVars);
// Variables can be defined inline as well.
const ref = submitActivityDefinitionForReviewEditorialRef({ versionId: ..., actorUid: ..., });

// You can also pass in a `DataConnect` instance to the `MutationRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = submitActivityDefinitionForReviewEditorialRef(dataConnect, submitActivityDefinitionForReviewEditorialVars);

// Call `executeMutation()` on the reference to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeMutation(ref);

console.log(data.submittedCount);

// Or, you can use the `Promise` API.
executeMutation(ref).then((response) => {
  const data = response.data;
  console.log(data.submittedCount);
});
```

## PublishLearningModuleVersionEditorial
You can execute the `PublishLearningModuleVersionEditorial` mutation using the following action shortcut function, or by calling `executeMutation()` after calling the following `MutationRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
publishLearningModuleVersionEditorial(vars: PublishLearningModuleVersionEditorialVariables): MutationPromise<PublishLearningModuleVersionEditorialData, PublishLearningModuleVersionEditorialVariables>;

interface PublishLearningModuleVersionEditorialRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (vars: PublishLearningModuleVersionEditorialVariables): MutationRef<PublishLearningModuleVersionEditorialData, PublishLearningModuleVersionEditorialVariables>;
}
export const publishLearningModuleVersionEditorialRef: PublishLearningModuleVersionEditorialRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `MutationRef` function.
```typescript
publishLearningModuleVersionEditorial(dc: DataConnect, vars: PublishLearningModuleVersionEditorialVariables): MutationPromise<PublishLearningModuleVersionEditorialData, PublishLearningModuleVersionEditorialVariables>;

interface PublishLearningModuleVersionEditorialRef {
  ...
  (dc: DataConnect, vars: PublishLearningModuleVersionEditorialVariables): MutationRef<PublishLearningModuleVersionEditorialData, PublishLearningModuleVersionEditorialVariables>;
}
export const publishLearningModuleVersionEditorialRef: PublishLearningModuleVersionEditorialRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the publishLearningModuleVersionEditorialRef:
```typescript
const name = publishLearningModuleVersionEditorialRef.operationName;
console.log(name);
```

### Variables
The `PublishLearningModuleVersionEditorial` mutation requires an argument of type `PublishLearningModuleVersionEditorialVariables`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:

```typescript
export interface PublishLearningModuleVersionEditorialVariables {
  versionId: UUIDString;
  actorUid: string;
}
```
### Return Type
Recall that executing the `PublishLearningModuleVersionEditorial` mutation returns a `MutationPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `PublishLearningModuleVersionEditorialData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface PublishLearningModuleVersionEditorialData {
  publishedCount?: number | null;
}
```
### Using `PublishLearningModuleVersionEditorial`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, publishLearningModuleVersionEditorial, PublishLearningModuleVersionEditorialVariables } from '@money-rank/dataconnect';

// The `PublishLearningModuleVersionEditorial` mutation requires an argument of type `PublishLearningModuleVersionEditorialVariables`:
const publishLearningModuleVersionEditorialVars: PublishLearningModuleVersionEditorialVariables = {
  versionId: ..., 
  actorUid: ..., 
};

// Call the `publishLearningModuleVersionEditorial()` function to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await publishLearningModuleVersionEditorial(publishLearningModuleVersionEditorialVars);
// Variables can be defined inline as well.
const { data } = await publishLearningModuleVersionEditorial({ versionId: ..., actorUid: ..., });

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await publishLearningModuleVersionEditorial(dataConnect, publishLearningModuleVersionEditorialVars);

console.log(data.publishedCount);

// Or, you can use the `Promise` API.
publishLearningModuleVersionEditorial(publishLearningModuleVersionEditorialVars).then((response) => {
  const data = response.data;
  console.log(data.publishedCount);
});
```

### Using `PublishLearningModuleVersionEditorial`'s `MutationRef` function

```typescript
import { getDataConnect, executeMutation } from 'firebase/data-connect';
import { connectorConfig, publishLearningModuleVersionEditorialRef, PublishLearningModuleVersionEditorialVariables } from '@money-rank/dataconnect';

// The `PublishLearningModuleVersionEditorial` mutation requires an argument of type `PublishLearningModuleVersionEditorialVariables`:
const publishLearningModuleVersionEditorialVars: PublishLearningModuleVersionEditorialVariables = {
  versionId: ..., 
  actorUid: ..., 
};

// Call the `publishLearningModuleVersionEditorialRef()` function to get a reference to the mutation.
const ref = publishLearningModuleVersionEditorialRef(publishLearningModuleVersionEditorialVars);
// Variables can be defined inline as well.
const ref = publishLearningModuleVersionEditorialRef({ versionId: ..., actorUid: ..., });

// You can also pass in a `DataConnect` instance to the `MutationRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = publishLearningModuleVersionEditorialRef(dataConnect, publishLearningModuleVersionEditorialVars);

// Call `executeMutation()` on the reference to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeMutation(ref);

console.log(data.publishedCount);

// Or, you can use the `Promise` API.
executeMutation(ref).then((response) => {
  const data = response.data;
  console.log(data.publishedCount);
});
```

## PublishActivityDefinitionVersionEditorial
You can execute the `PublishActivityDefinitionVersionEditorial` mutation using the following action shortcut function, or by calling `executeMutation()` after calling the following `MutationRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
publishActivityDefinitionVersionEditorial(vars: PublishActivityDefinitionVersionEditorialVariables): MutationPromise<PublishActivityDefinitionVersionEditorialData, PublishActivityDefinitionVersionEditorialVariables>;

interface PublishActivityDefinitionVersionEditorialRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (vars: PublishActivityDefinitionVersionEditorialVariables): MutationRef<PublishActivityDefinitionVersionEditorialData, PublishActivityDefinitionVersionEditorialVariables>;
}
export const publishActivityDefinitionVersionEditorialRef: PublishActivityDefinitionVersionEditorialRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `MutationRef` function.
```typescript
publishActivityDefinitionVersionEditorial(dc: DataConnect, vars: PublishActivityDefinitionVersionEditorialVariables): MutationPromise<PublishActivityDefinitionVersionEditorialData, PublishActivityDefinitionVersionEditorialVariables>;

interface PublishActivityDefinitionVersionEditorialRef {
  ...
  (dc: DataConnect, vars: PublishActivityDefinitionVersionEditorialVariables): MutationRef<PublishActivityDefinitionVersionEditorialData, PublishActivityDefinitionVersionEditorialVariables>;
}
export const publishActivityDefinitionVersionEditorialRef: PublishActivityDefinitionVersionEditorialRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the publishActivityDefinitionVersionEditorialRef:
```typescript
const name = publishActivityDefinitionVersionEditorialRef.operationName;
console.log(name);
```

### Variables
The `PublishActivityDefinitionVersionEditorial` mutation requires an argument of type `PublishActivityDefinitionVersionEditorialVariables`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:

```typescript
export interface PublishActivityDefinitionVersionEditorialVariables {
  versionId: UUIDString;
  actorUid: string;
}
```
### Return Type
Recall that executing the `PublishActivityDefinitionVersionEditorial` mutation returns a `MutationPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `PublishActivityDefinitionVersionEditorialData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface PublishActivityDefinitionVersionEditorialData {
  publishedCount?: number | null;
}
```
### Using `PublishActivityDefinitionVersionEditorial`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, publishActivityDefinitionVersionEditorial, PublishActivityDefinitionVersionEditorialVariables } from '@money-rank/dataconnect';

// The `PublishActivityDefinitionVersionEditorial` mutation requires an argument of type `PublishActivityDefinitionVersionEditorialVariables`:
const publishActivityDefinitionVersionEditorialVars: PublishActivityDefinitionVersionEditorialVariables = {
  versionId: ..., 
  actorUid: ..., 
};

// Call the `publishActivityDefinitionVersionEditorial()` function to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await publishActivityDefinitionVersionEditorial(publishActivityDefinitionVersionEditorialVars);
// Variables can be defined inline as well.
const { data } = await publishActivityDefinitionVersionEditorial({ versionId: ..., actorUid: ..., });

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await publishActivityDefinitionVersionEditorial(dataConnect, publishActivityDefinitionVersionEditorialVars);

console.log(data.publishedCount);

// Or, you can use the `Promise` API.
publishActivityDefinitionVersionEditorial(publishActivityDefinitionVersionEditorialVars).then((response) => {
  const data = response.data;
  console.log(data.publishedCount);
});
```

### Using `PublishActivityDefinitionVersionEditorial`'s `MutationRef` function

```typescript
import { getDataConnect, executeMutation } from 'firebase/data-connect';
import { connectorConfig, publishActivityDefinitionVersionEditorialRef, PublishActivityDefinitionVersionEditorialVariables } from '@money-rank/dataconnect';

// The `PublishActivityDefinitionVersionEditorial` mutation requires an argument of type `PublishActivityDefinitionVersionEditorialVariables`:
const publishActivityDefinitionVersionEditorialVars: PublishActivityDefinitionVersionEditorialVariables = {
  versionId: ..., 
  actorUid: ..., 
};

// Call the `publishActivityDefinitionVersionEditorialRef()` function to get a reference to the mutation.
const ref = publishActivityDefinitionVersionEditorialRef(publishActivityDefinitionVersionEditorialVars);
// Variables can be defined inline as well.
const ref = publishActivityDefinitionVersionEditorialRef({ versionId: ..., actorUid: ..., });

// You can also pass in a `DataConnect` instance to the `MutationRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = publishActivityDefinitionVersionEditorialRef(dataConnect, publishActivityDefinitionVersionEditorialVars);

// Call `executeMutation()` on the reference to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeMutation(ref);

console.log(data.publishedCount);

// Or, you can use the `Promise` API.
executeMutation(ref).then((response) => {
  const data = response.data;
  console.log(data.publishedCount);
});
```

## CreateResearchReviewEditorial
You can execute the `CreateResearchReviewEditorial` mutation using the following action shortcut function, or by calling `executeMutation()` after calling the following `MutationRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
createResearchReviewEditorial(vars: CreateResearchReviewEditorialVariables): MutationPromise<CreateResearchReviewEditorialData, CreateResearchReviewEditorialVariables>;

interface CreateResearchReviewEditorialRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (vars: CreateResearchReviewEditorialVariables): MutationRef<CreateResearchReviewEditorialData, CreateResearchReviewEditorialVariables>;
}
export const createResearchReviewEditorialRef: CreateResearchReviewEditorialRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `MutationRef` function.
```typescript
createResearchReviewEditorial(dc: DataConnect, vars: CreateResearchReviewEditorialVariables): MutationPromise<CreateResearchReviewEditorialData, CreateResearchReviewEditorialVariables>;

interface CreateResearchReviewEditorialRef {
  ...
  (dc: DataConnect, vars: CreateResearchReviewEditorialVariables): MutationRef<CreateResearchReviewEditorialData, CreateResearchReviewEditorialVariables>;
}
export const createResearchReviewEditorialRef: CreateResearchReviewEditorialRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the createResearchReviewEditorialRef:
```typescript
const name = createResearchReviewEditorialRef.operationName;
console.log(name);
```

### Variables
The `CreateResearchReviewEditorial` mutation requires an argument of type `CreateResearchReviewEditorialVariables`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:

```typescript
export interface CreateResearchReviewEditorialVariables {
  reviewId: UUIDString;
  activityKey: string;
  factKey: string;
  title: string;
  claim: string;
  sourceUrl: string;
  proposedBy: string;
  actorUid: string;
}
```
### Return Type
Recall that executing the `CreateResearchReviewEditorial` mutation returns a `MutationPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `CreateResearchReviewEditorialData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface CreateResearchReviewEditorialData {
  researchReview_insert: ResearchReview_Key;
  editorialAuditLog_insert: EditorialAuditLog_Key;
}
```
### Using `CreateResearchReviewEditorial`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, createResearchReviewEditorial, CreateResearchReviewEditorialVariables } from '@money-rank/dataconnect';

// The `CreateResearchReviewEditorial` mutation requires an argument of type `CreateResearchReviewEditorialVariables`:
const createResearchReviewEditorialVars: CreateResearchReviewEditorialVariables = {
  reviewId: ..., 
  activityKey: ..., 
  factKey: ..., 
  title: ..., 
  claim: ..., 
  sourceUrl: ..., 
  proposedBy: ..., 
  actorUid: ..., 
};

// Call the `createResearchReviewEditorial()` function to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await createResearchReviewEditorial(createResearchReviewEditorialVars);
// Variables can be defined inline as well.
const { data } = await createResearchReviewEditorial({ reviewId: ..., activityKey: ..., factKey: ..., title: ..., claim: ..., sourceUrl: ..., proposedBy: ..., actorUid: ..., });

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await createResearchReviewEditorial(dataConnect, createResearchReviewEditorialVars);

console.log(data.researchReview_insert);
console.log(data.editorialAuditLog_insert);

// Or, you can use the `Promise` API.
createResearchReviewEditorial(createResearchReviewEditorialVars).then((response) => {
  const data = response.data;
  console.log(data.researchReview_insert);
  console.log(data.editorialAuditLog_insert);
});
```

### Using `CreateResearchReviewEditorial`'s `MutationRef` function

```typescript
import { getDataConnect, executeMutation } from 'firebase/data-connect';
import { connectorConfig, createResearchReviewEditorialRef, CreateResearchReviewEditorialVariables } from '@money-rank/dataconnect';

// The `CreateResearchReviewEditorial` mutation requires an argument of type `CreateResearchReviewEditorialVariables`:
const createResearchReviewEditorialVars: CreateResearchReviewEditorialVariables = {
  reviewId: ..., 
  activityKey: ..., 
  factKey: ..., 
  title: ..., 
  claim: ..., 
  sourceUrl: ..., 
  proposedBy: ..., 
  actorUid: ..., 
};

// Call the `createResearchReviewEditorialRef()` function to get a reference to the mutation.
const ref = createResearchReviewEditorialRef(createResearchReviewEditorialVars);
// Variables can be defined inline as well.
const ref = createResearchReviewEditorialRef({ reviewId: ..., activityKey: ..., factKey: ..., title: ..., claim: ..., sourceUrl: ..., proposedBy: ..., actorUid: ..., });

// You can also pass in a `DataConnect` instance to the `MutationRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = createResearchReviewEditorialRef(dataConnect, createResearchReviewEditorialVars);

// Call `executeMutation()` on the reference to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeMutation(ref);

console.log(data.researchReview_insert);
console.log(data.editorialAuditLog_insert);

// Or, you can use the `Promise` API.
executeMutation(ref).then((response) => {
  const data = response.data;
  console.log(data.researchReview_insert);
  console.log(data.editorialAuditLog_insert);
});
```

## ReviewResearchEditorial
You can execute the `ReviewResearchEditorial` mutation using the following action shortcut function, or by calling `executeMutation()` after calling the following `MutationRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
reviewResearchEditorial(vars: ReviewResearchEditorialVariables): MutationPromise<ReviewResearchEditorialData, ReviewResearchEditorialVariables>;

interface ReviewResearchEditorialRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (vars: ReviewResearchEditorialVariables): MutationRef<ReviewResearchEditorialData, ReviewResearchEditorialVariables>;
}
export const reviewResearchEditorialRef: ReviewResearchEditorialRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `MutationRef` function.
```typescript
reviewResearchEditorial(dc: DataConnect, vars: ReviewResearchEditorialVariables): MutationPromise<ReviewResearchEditorialData, ReviewResearchEditorialVariables>;

interface ReviewResearchEditorialRef {
  ...
  (dc: DataConnect, vars: ReviewResearchEditorialVariables): MutationRef<ReviewResearchEditorialData, ReviewResearchEditorialVariables>;
}
export const reviewResearchEditorialRef: ReviewResearchEditorialRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the reviewResearchEditorialRef:
```typescript
const name = reviewResearchEditorialRef.operationName;
console.log(name);
```

### Variables
The `ReviewResearchEditorial` mutation requires an argument of type `ReviewResearchEditorialVariables`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:

```typescript
export interface ReviewResearchEditorialVariables {
  reviewId: UUIDString;
  status: ResearchReviewStatus;
  reviewNotes?: string | null;
  actorUid: string;
}
```
### Return Type
Recall that executing the `ReviewResearchEditorial` mutation returns a `MutationPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `ReviewResearchEditorialData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface ReviewResearchEditorialData {
  reviewedCount?: number | null;
}
```
### Using `ReviewResearchEditorial`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, reviewResearchEditorial, ReviewResearchEditorialVariables } from '@money-rank/dataconnect';

// The `ReviewResearchEditorial` mutation requires an argument of type `ReviewResearchEditorialVariables`:
const reviewResearchEditorialVars: ReviewResearchEditorialVariables = {
  reviewId: ..., 
  status: ..., 
  reviewNotes: ..., // optional
  actorUid: ..., 
};

// Call the `reviewResearchEditorial()` function to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await reviewResearchEditorial(reviewResearchEditorialVars);
// Variables can be defined inline as well.
const { data } = await reviewResearchEditorial({ reviewId: ..., status: ..., reviewNotes: ..., actorUid: ..., });

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await reviewResearchEditorial(dataConnect, reviewResearchEditorialVars);

console.log(data.reviewedCount);

// Or, you can use the `Promise` API.
reviewResearchEditorial(reviewResearchEditorialVars).then((response) => {
  const data = response.data;
  console.log(data.reviewedCount);
});
```

### Using `ReviewResearchEditorial`'s `MutationRef` function

```typescript
import { getDataConnect, executeMutation } from 'firebase/data-connect';
import { connectorConfig, reviewResearchEditorialRef, ReviewResearchEditorialVariables } from '@money-rank/dataconnect';

// The `ReviewResearchEditorial` mutation requires an argument of type `ReviewResearchEditorialVariables`:
const reviewResearchEditorialVars: ReviewResearchEditorialVariables = {
  reviewId: ..., 
  status: ..., 
  reviewNotes: ..., // optional
  actorUid: ..., 
};

// Call the `reviewResearchEditorialRef()` function to get a reference to the mutation.
const ref = reviewResearchEditorialRef(reviewResearchEditorialVars);
// Variables can be defined inline as well.
const ref = reviewResearchEditorialRef({ reviewId: ..., status: ..., reviewNotes: ..., actorUid: ..., });

// You can also pass in a `DataConnect` instance to the `MutationRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = reviewResearchEditorialRef(dataConnect, reviewResearchEditorialVars);

// Call `executeMutation()` on the reference to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeMutation(ref);

console.log(data.reviewedCount);

// Or, you can use the `Promise` API.
executeMutation(ref).then((response) => {
  const data = response.data;
  console.log(data.reviewedCount);
});
```

## CreateContentAssetEditorial
You can execute the `CreateContentAssetEditorial` mutation using the following action shortcut function, or by calling `executeMutation()` after calling the following `MutationRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
createContentAssetEditorial(vars: CreateContentAssetEditorialVariables): MutationPromise<CreateContentAssetEditorialData, CreateContentAssetEditorialVariables>;

interface CreateContentAssetEditorialRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (vars: CreateContentAssetEditorialVariables): MutationRef<CreateContentAssetEditorialData, CreateContentAssetEditorialVariables>;
}
export const createContentAssetEditorialRef: CreateContentAssetEditorialRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `MutationRef` function.
```typescript
createContentAssetEditorial(dc: DataConnect, vars: CreateContentAssetEditorialVariables): MutationPromise<CreateContentAssetEditorialData, CreateContentAssetEditorialVariables>;

interface CreateContentAssetEditorialRef {
  ...
  (dc: DataConnect, vars: CreateContentAssetEditorialVariables): MutationRef<CreateContentAssetEditorialData, CreateContentAssetEditorialVariables>;
}
export const createContentAssetEditorialRef: CreateContentAssetEditorialRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the createContentAssetEditorialRef:
```typescript
const name = createContentAssetEditorialRef.operationName;
console.log(name);
```

### Variables
The `CreateContentAssetEditorial` mutation requires an argument of type `CreateContentAssetEditorialVariables`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:

```typescript
export interface CreateContentAssetEditorialVariables {
  assetId: UUIDString;
  entityType: EditorialEntityType;
  entityId: UUIDString;
  assetType: ContentAssetType;
  displayName: string;
  url: string;
  storagePath: string;
  mimeType: string;
  sizeBytes: Int64String;
  sha256: string;
  actorUid: string;
}
```
### Return Type
Recall that executing the `CreateContentAssetEditorial` mutation returns a `MutationPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `CreateContentAssetEditorialData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface CreateContentAssetEditorialData {
  createdAsset?: unknown | null;
}
```
### Using `CreateContentAssetEditorial`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, createContentAssetEditorial, CreateContentAssetEditorialVariables } from '@money-rank/dataconnect';

// The `CreateContentAssetEditorial` mutation requires an argument of type `CreateContentAssetEditorialVariables`:
const createContentAssetEditorialVars: CreateContentAssetEditorialVariables = {
  assetId: ..., 
  entityType: ..., 
  entityId: ..., 
  assetType: ..., 
  displayName: ..., 
  url: ..., 
  storagePath: ..., 
  mimeType: ..., 
  sizeBytes: ..., 
  sha256: ..., 
  actorUid: ..., 
};

// Call the `createContentAssetEditorial()` function to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await createContentAssetEditorial(createContentAssetEditorialVars);
// Variables can be defined inline as well.
const { data } = await createContentAssetEditorial({ assetId: ..., entityType: ..., entityId: ..., assetType: ..., displayName: ..., url: ..., storagePath: ..., mimeType: ..., sizeBytes: ..., sha256: ..., actorUid: ..., });

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await createContentAssetEditorial(dataConnect, createContentAssetEditorialVars);

console.log(data.createdAsset);

// Or, you can use the `Promise` API.
createContentAssetEditorial(createContentAssetEditorialVars).then((response) => {
  const data = response.data;
  console.log(data.createdAsset);
});
```

### Using `CreateContentAssetEditorial`'s `MutationRef` function

```typescript
import { getDataConnect, executeMutation } from 'firebase/data-connect';
import { connectorConfig, createContentAssetEditorialRef, CreateContentAssetEditorialVariables } from '@money-rank/dataconnect';

// The `CreateContentAssetEditorial` mutation requires an argument of type `CreateContentAssetEditorialVariables`:
const createContentAssetEditorialVars: CreateContentAssetEditorialVariables = {
  assetId: ..., 
  entityType: ..., 
  entityId: ..., 
  assetType: ..., 
  displayName: ..., 
  url: ..., 
  storagePath: ..., 
  mimeType: ..., 
  sizeBytes: ..., 
  sha256: ..., 
  actorUid: ..., 
};

// Call the `createContentAssetEditorialRef()` function to get a reference to the mutation.
const ref = createContentAssetEditorialRef(createContentAssetEditorialVars);
// Variables can be defined inline as well.
const ref = createContentAssetEditorialRef({ assetId: ..., entityType: ..., entityId: ..., assetType: ..., displayName: ..., url: ..., storagePath: ..., mimeType: ..., sizeBytes: ..., sha256: ..., actorUid: ..., });

// You can also pass in a `DataConnect` instance to the `MutationRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = createContentAssetEditorialRef(dataConnect, createContentAssetEditorialVars);

// Call `executeMutation()` on the reference to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeMutation(ref);

console.log(data.createdAsset);

// Or, you can use the `Promise` API.
executeMutation(ref).then((response) => {
  const data = response.data;
  console.log(data.createdAsset);
});
```

## UpsertMyProfileWithPhoto
You can execute the `UpsertMyProfileWithPhoto` mutation using the following action shortcut function, or by calling `executeMutation()` after calling the following `MutationRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
upsertMyProfileWithPhoto(vars: UpsertMyProfileWithPhotoVariables): MutationPromise<UpsertMyProfileWithPhotoData, UpsertMyProfileWithPhotoVariables>;

interface UpsertMyProfileWithPhotoRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (vars: UpsertMyProfileWithPhotoVariables): MutationRef<UpsertMyProfileWithPhotoData, UpsertMyProfileWithPhotoVariables>;
}
export const upsertMyProfileWithPhotoRef: UpsertMyProfileWithPhotoRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `MutationRef` function.
```typescript
upsertMyProfileWithPhoto(dc: DataConnect, vars: UpsertMyProfileWithPhotoVariables): MutationPromise<UpsertMyProfileWithPhotoData, UpsertMyProfileWithPhotoVariables>;

interface UpsertMyProfileWithPhotoRef {
  ...
  (dc: DataConnect, vars: UpsertMyProfileWithPhotoVariables): MutationRef<UpsertMyProfileWithPhotoData, UpsertMyProfileWithPhotoVariables>;
}
export const upsertMyProfileWithPhotoRef: UpsertMyProfileWithPhotoRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the upsertMyProfileWithPhotoRef:
```typescript
const name = upsertMyProfileWithPhotoRef.operationName;
console.log(name);
```

### Variables
The `UpsertMyProfileWithPhoto` mutation requires an argument of type `UpsertMyProfileWithPhotoVariables`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:

```typescript
export interface UpsertMyProfileWithPhotoVariables {
  preferredName: string;
  classGroup: StudentClass;
  avatarUrl: string;
}
```
### Return Type
Recall that executing the `UpsertMyProfileWithPhoto` mutation returns a `MutationPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `UpsertMyProfileWithPhotoData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface UpsertMyProfileWithPhotoData {
  user_upsert: User_Key;
}
```
### Using `UpsertMyProfileWithPhoto`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, upsertMyProfileWithPhoto, UpsertMyProfileWithPhotoVariables } from '@money-rank/dataconnect';

// The `UpsertMyProfileWithPhoto` mutation requires an argument of type `UpsertMyProfileWithPhotoVariables`:
const upsertMyProfileWithPhotoVars: UpsertMyProfileWithPhotoVariables = {
  preferredName: ..., 
  classGroup: ..., 
  avatarUrl: ..., 
};

// Call the `upsertMyProfileWithPhoto()` function to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await upsertMyProfileWithPhoto(upsertMyProfileWithPhotoVars);
// Variables can be defined inline as well.
const { data } = await upsertMyProfileWithPhoto({ preferredName: ..., classGroup: ..., avatarUrl: ..., });

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await upsertMyProfileWithPhoto(dataConnect, upsertMyProfileWithPhotoVars);

console.log(data.user_upsert);

// Or, you can use the `Promise` API.
upsertMyProfileWithPhoto(upsertMyProfileWithPhotoVars).then((response) => {
  const data = response.data;
  console.log(data.user_upsert);
});
```

### Using `UpsertMyProfileWithPhoto`'s `MutationRef` function

```typescript
import { getDataConnect, executeMutation } from 'firebase/data-connect';
import { connectorConfig, upsertMyProfileWithPhotoRef, UpsertMyProfileWithPhotoVariables } from '@money-rank/dataconnect';

// The `UpsertMyProfileWithPhoto` mutation requires an argument of type `UpsertMyProfileWithPhotoVariables`:
const upsertMyProfileWithPhotoVars: UpsertMyProfileWithPhotoVariables = {
  preferredName: ..., 
  classGroup: ..., 
  avatarUrl: ..., 
};

// Call the `upsertMyProfileWithPhotoRef()` function to get a reference to the mutation.
const ref = upsertMyProfileWithPhotoRef(upsertMyProfileWithPhotoVars);
// Variables can be defined inline as well.
const ref = upsertMyProfileWithPhotoRef({ preferredName: ..., classGroup: ..., avatarUrl: ..., });

// You can also pass in a `DataConnect` instance to the `MutationRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = upsertMyProfileWithPhotoRef(dataConnect, upsertMyProfileWithPhotoVars);

// Call `executeMutation()` on the reference to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeMutation(ref);

console.log(data.user_upsert);

// Or, you can use the `Promise` API.
executeMutation(ref).then((response) => {
  const data = response.data;
  console.log(data.user_upsert);
});
```

## UpsertMyProfileWithoutSyncedPhoto
You can execute the `UpsertMyProfileWithoutSyncedPhoto` mutation using the following action shortcut function, or by calling `executeMutation()` after calling the following `MutationRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
upsertMyProfileWithoutSyncedPhoto(vars: UpsertMyProfileWithoutSyncedPhotoVariables): MutationPromise<UpsertMyProfileWithoutSyncedPhotoData, UpsertMyProfileWithoutSyncedPhotoVariables>;

interface UpsertMyProfileWithoutSyncedPhotoRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (vars: UpsertMyProfileWithoutSyncedPhotoVariables): MutationRef<UpsertMyProfileWithoutSyncedPhotoData, UpsertMyProfileWithoutSyncedPhotoVariables>;
}
export const upsertMyProfileWithoutSyncedPhotoRef: UpsertMyProfileWithoutSyncedPhotoRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `MutationRef` function.
```typescript
upsertMyProfileWithoutSyncedPhoto(dc: DataConnect, vars: UpsertMyProfileWithoutSyncedPhotoVariables): MutationPromise<UpsertMyProfileWithoutSyncedPhotoData, UpsertMyProfileWithoutSyncedPhotoVariables>;

interface UpsertMyProfileWithoutSyncedPhotoRef {
  ...
  (dc: DataConnect, vars: UpsertMyProfileWithoutSyncedPhotoVariables): MutationRef<UpsertMyProfileWithoutSyncedPhotoData, UpsertMyProfileWithoutSyncedPhotoVariables>;
}
export const upsertMyProfileWithoutSyncedPhotoRef: UpsertMyProfileWithoutSyncedPhotoRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the upsertMyProfileWithoutSyncedPhotoRef:
```typescript
const name = upsertMyProfileWithoutSyncedPhotoRef.operationName;
console.log(name);
```

### Variables
The `UpsertMyProfileWithoutSyncedPhoto` mutation requires an argument of type `UpsertMyProfileWithoutSyncedPhotoVariables`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:

```typescript
export interface UpsertMyProfileWithoutSyncedPhotoVariables {
  preferredName: string;
  classGroup: StudentClass;
}
```
### Return Type
Recall that executing the `UpsertMyProfileWithoutSyncedPhoto` mutation returns a `MutationPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `UpsertMyProfileWithoutSyncedPhotoData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface UpsertMyProfileWithoutSyncedPhotoData {
  user_upsert: User_Key;
}
```
### Using `UpsertMyProfileWithoutSyncedPhoto`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, upsertMyProfileWithoutSyncedPhoto, UpsertMyProfileWithoutSyncedPhotoVariables } from '@money-rank/dataconnect';

// The `UpsertMyProfileWithoutSyncedPhoto` mutation requires an argument of type `UpsertMyProfileWithoutSyncedPhotoVariables`:
const upsertMyProfileWithoutSyncedPhotoVars: UpsertMyProfileWithoutSyncedPhotoVariables = {
  preferredName: ..., 
  classGroup: ..., 
};

// Call the `upsertMyProfileWithoutSyncedPhoto()` function to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await upsertMyProfileWithoutSyncedPhoto(upsertMyProfileWithoutSyncedPhotoVars);
// Variables can be defined inline as well.
const { data } = await upsertMyProfileWithoutSyncedPhoto({ preferredName: ..., classGroup: ..., });

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await upsertMyProfileWithoutSyncedPhoto(dataConnect, upsertMyProfileWithoutSyncedPhotoVars);

console.log(data.user_upsert);

// Or, you can use the `Promise` API.
upsertMyProfileWithoutSyncedPhoto(upsertMyProfileWithoutSyncedPhotoVars).then((response) => {
  const data = response.data;
  console.log(data.user_upsert);
});
```

### Using `UpsertMyProfileWithoutSyncedPhoto`'s `MutationRef` function

```typescript
import { getDataConnect, executeMutation } from 'firebase/data-connect';
import { connectorConfig, upsertMyProfileWithoutSyncedPhotoRef, UpsertMyProfileWithoutSyncedPhotoVariables } from '@money-rank/dataconnect';

// The `UpsertMyProfileWithoutSyncedPhoto` mutation requires an argument of type `UpsertMyProfileWithoutSyncedPhotoVariables`:
const upsertMyProfileWithoutSyncedPhotoVars: UpsertMyProfileWithoutSyncedPhotoVariables = {
  preferredName: ..., 
  classGroup: ..., 
};

// Call the `upsertMyProfileWithoutSyncedPhotoRef()` function to get a reference to the mutation.
const ref = upsertMyProfileWithoutSyncedPhotoRef(upsertMyProfileWithoutSyncedPhotoVars);
// Variables can be defined inline as well.
const ref = upsertMyProfileWithoutSyncedPhotoRef({ preferredName: ..., classGroup: ..., });

// You can also pass in a `DataConnect` instance to the `MutationRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = upsertMyProfileWithoutSyncedPhotoRef(dataConnect, upsertMyProfileWithoutSyncedPhotoVars);

// Call `executeMutation()` on the reference to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeMutation(ref);

console.log(data.user_upsert);

// Or, you can use the `Promise` API.
executeMutation(ref).then((response) => {
  const data = response.data;
  console.log(data.user_upsert);
});
```

## SetUserRoleByEmail
You can execute the `SetUserRoleByEmail` mutation using the following action shortcut function, or by calling `executeMutation()` after calling the following `MutationRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
setUserRoleByEmail(vars: SetUserRoleByEmailVariables): MutationPromise<SetUserRoleByEmailData, SetUserRoleByEmailVariables>;

interface SetUserRoleByEmailRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (vars: SetUserRoleByEmailVariables): MutationRef<SetUserRoleByEmailData, SetUserRoleByEmailVariables>;
}
export const setUserRoleByEmailRef: SetUserRoleByEmailRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `MutationRef` function.
```typescript
setUserRoleByEmail(dc: DataConnect, vars: SetUserRoleByEmailVariables): MutationPromise<SetUserRoleByEmailData, SetUserRoleByEmailVariables>;

interface SetUserRoleByEmailRef {
  ...
  (dc: DataConnect, vars: SetUserRoleByEmailVariables): MutationRef<SetUserRoleByEmailData, SetUserRoleByEmailVariables>;
}
export const setUserRoleByEmailRef: SetUserRoleByEmailRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the setUserRoleByEmailRef:
```typescript
const name = setUserRoleByEmailRef.operationName;
console.log(name);
```

### Variables
The `SetUserRoleByEmail` mutation requires an argument of type `SetUserRoleByEmailVariables`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:

```typescript
export interface SetUserRoleByEmailVariables {
  email: string;
  role: UserRole;
}
```
### Return Type
Recall that executing the `SetUserRoleByEmail` mutation returns a `MutationPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `SetUserRoleByEmailData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface SetUserRoleByEmailData {
  updatedUser?: unknown | null;
}
```
### Using `SetUserRoleByEmail`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, setUserRoleByEmail, SetUserRoleByEmailVariables } from '@money-rank/dataconnect';

// The `SetUserRoleByEmail` mutation requires an argument of type `SetUserRoleByEmailVariables`:
const setUserRoleByEmailVars: SetUserRoleByEmailVariables = {
  email: ..., 
  role: ..., 
};

// Call the `setUserRoleByEmail()` function to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await setUserRoleByEmail(setUserRoleByEmailVars);
// Variables can be defined inline as well.
const { data } = await setUserRoleByEmail({ email: ..., role: ..., });

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await setUserRoleByEmail(dataConnect, setUserRoleByEmailVars);

console.log(data.updatedUser);

// Or, you can use the `Promise` API.
setUserRoleByEmail(setUserRoleByEmailVars).then((response) => {
  const data = response.data;
  console.log(data.updatedUser);
});
```

### Using `SetUserRoleByEmail`'s `MutationRef` function

```typescript
import { getDataConnect, executeMutation } from 'firebase/data-connect';
import { connectorConfig, setUserRoleByEmailRef, SetUserRoleByEmailVariables } from '@money-rank/dataconnect';

// The `SetUserRoleByEmail` mutation requires an argument of type `SetUserRoleByEmailVariables`:
const setUserRoleByEmailVars: SetUserRoleByEmailVariables = {
  email: ..., 
  role: ..., 
};

// Call the `setUserRoleByEmailRef()` function to get a reference to the mutation.
const ref = setUserRoleByEmailRef(setUserRoleByEmailVars);
// Variables can be defined inline as well.
const ref = setUserRoleByEmailRef({ email: ..., role: ..., });

// You can also pass in a `DataConnect` instance to the `MutationRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = setUserRoleByEmailRef(dataConnect, setUserRoleByEmailVars);

// Call `executeMutation()` on the reference to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeMutation(ref);

console.log(data.updatedUser);

// Or, you can use the `Promise` API.
executeMutation(ref).then((response) => {
  const data = response.data;
  console.log(data.updatedUser);
});
```

## UpsertStudentProgress
You can execute the `UpsertStudentProgress` mutation using the following action shortcut function, or by calling `executeMutation()` after calling the following `MutationRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
upsertStudentProgress(vars: UpsertStudentProgressVariables): MutationPromise<UpsertStudentProgressData, UpsertStudentProgressVariables>;

interface UpsertStudentProgressRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (vars: UpsertStudentProgressVariables): MutationRef<UpsertStudentProgressData, UpsertStudentProgressVariables>;
}
export const upsertStudentProgressRef: UpsertStudentProgressRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `MutationRef` function.
```typescript
upsertStudentProgress(dc: DataConnect, vars: UpsertStudentProgressVariables): MutationPromise<UpsertStudentProgressData, UpsertStudentProgressVariables>;

interface UpsertStudentProgressRef {
  ...
  (dc: DataConnect, vars: UpsertStudentProgressVariables): MutationRef<UpsertStudentProgressData, UpsertStudentProgressVariables>;
}
export const upsertStudentProgressRef: UpsertStudentProgressRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the upsertStudentProgressRef:
```typescript
const name = upsertStudentProgressRef.operationName;
console.log(name);
```

### Variables
The `UpsertStudentProgress` mutation requires an argument of type `UpsertStudentProgressVariables`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:

```typescript
export interface UpsertStudentProgressVariables {
  studentUid: string;
  phaseNumber: number;
  status: ProgressStatus;
  score: number;
  attempts: number;
  correctAnswers: number;
  wrongAnswers: number;
  startedAt?: TimestampString | null;
  completedAt?: TimestampString | null;
}
```
### Return Type
Recall that executing the `UpsertStudentProgress` mutation returns a `MutationPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `UpsertStudentProgressData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface UpsertStudentProgressData {
  studentProgress_upsert: StudentProgress_Key;
}
```
### Using `UpsertStudentProgress`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, upsertStudentProgress, UpsertStudentProgressVariables } from '@money-rank/dataconnect';

// The `UpsertStudentProgress` mutation requires an argument of type `UpsertStudentProgressVariables`:
const upsertStudentProgressVars: UpsertStudentProgressVariables = {
  studentUid: ..., 
  phaseNumber: ..., 
  status: ..., 
  score: ..., 
  attempts: ..., 
  correctAnswers: ..., 
  wrongAnswers: ..., 
  startedAt: ..., // optional
  completedAt: ..., // optional
};

// Call the `upsertStudentProgress()` function to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await upsertStudentProgress(upsertStudentProgressVars);
// Variables can be defined inline as well.
const { data } = await upsertStudentProgress({ studentUid: ..., phaseNumber: ..., status: ..., score: ..., attempts: ..., correctAnswers: ..., wrongAnswers: ..., startedAt: ..., completedAt: ..., });

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await upsertStudentProgress(dataConnect, upsertStudentProgressVars);

console.log(data.studentProgress_upsert);

// Or, you can use the `Promise` API.
upsertStudentProgress(upsertStudentProgressVars).then((response) => {
  const data = response.data;
  console.log(data.studentProgress_upsert);
});
```

### Using `UpsertStudentProgress`'s `MutationRef` function

```typescript
import { getDataConnect, executeMutation } from 'firebase/data-connect';
import { connectorConfig, upsertStudentProgressRef, UpsertStudentProgressVariables } from '@money-rank/dataconnect';

// The `UpsertStudentProgress` mutation requires an argument of type `UpsertStudentProgressVariables`:
const upsertStudentProgressVars: UpsertStudentProgressVariables = {
  studentUid: ..., 
  phaseNumber: ..., 
  status: ..., 
  score: ..., 
  attempts: ..., 
  correctAnswers: ..., 
  wrongAnswers: ..., 
  startedAt: ..., // optional
  completedAt: ..., // optional
};

// Call the `upsertStudentProgressRef()` function to get a reference to the mutation.
const ref = upsertStudentProgressRef(upsertStudentProgressVars);
// Variables can be defined inline as well.
const ref = upsertStudentProgressRef({ studentUid: ..., phaseNumber: ..., status: ..., score: ..., attempts: ..., correctAnswers: ..., wrongAnswers: ..., startedAt: ..., completedAt: ..., });

// You can also pass in a `DataConnect` instance to the `MutationRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = upsertStudentProgressRef(dataConnect, upsertStudentProgressVars);

// Call `executeMutation()` on the reference to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeMutation(ref);

console.log(data.studentProgress_upsert);

// Or, you can use the `Promise` API.
executeMutation(ref).then((response) => {
  const data = response.data;
  console.log(data.studentProgress_upsert);
});
```

## ApplyCapiCoinTransaction
You can execute the `ApplyCapiCoinTransaction` mutation using the following action shortcut function, or by calling `executeMutation()` after calling the following `MutationRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
applyCapiCoinTransaction(vars: ApplyCapiCoinTransactionVariables): MutationPromise<ApplyCapiCoinTransactionData, ApplyCapiCoinTransactionVariables>;

interface ApplyCapiCoinTransactionRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (vars: ApplyCapiCoinTransactionVariables): MutationRef<ApplyCapiCoinTransactionData, ApplyCapiCoinTransactionVariables>;
}
export const applyCapiCoinTransactionRef: ApplyCapiCoinTransactionRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `MutationRef` function.
```typescript
applyCapiCoinTransaction(dc: DataConnect, vars: ApplyCapiCoinTransactionVariables): MutationPromise<ApplyCapiCoinTransactionData, ApplyCapiCoinTransactionVariables>;

interface ApplyCapiCoinTransactionRef {
  ...
  (dc: DataConnect, vars: ApplyCapiCoinTransactionVariables): MutationRef<ApplyCapiCoinTransactionData, ApplyCapiCoinTransactionVariables>;
}
export const applyCapiCoinTransactionRef: ApplyCapiCoinTransactionRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the applyCapiCoinTransactionRef:
```typescript
const name = applyCapiCoinTransactionRef.operationName;
console.log(name);
```

### Variables
The `ApplyCapiCoinTransaction` mutation requires an argument of type `ApplyCapiCoinTransactionVariables`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:

```typescript
export interface ApplyCapiCoinTransactionVariables {
  studentUid: string;
  amount: number;
  transactionType: CapiCoinTransactionType;
  reason: string;
  sourceId?: string | null;
}
```
### Return Type
Recall that executing the `ApplyCapiCoinTransaction` mutation returns a `MutationPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `ApplyCapiCoinTransactionData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface ApplyCapiCoinTransactionData {
  user_update?: User_Key | null;
  capiCoinTransaction_insert: CapiCoinTransaction_Key;
}
```
### Using `ApplyCapiCoinTransaction`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, applyCapiCoinTransaction, ApplyCapiCoinTransactionVariables } from '@money-rank/dataconnect';

// The `ApplyCapiCoinTransaction` mutation requires an argument of type `ApplyCapiCoinTransactionVariables`:
const applyCapiCoinTransactionVars: ApplyCapiCoinTransactionVariables = {
  studentUid: ..., 
  amount: ..., 
  transactionType: ..., 
  reason: ..., 
  sourceId: ..., // optional
};

// Call the `applyCapiCoinTransaction()` function to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await applyCapiCoinTransaction(applyCapiCoinTransactionVars);
// Variables can be defined inline as well.
const { data } = await applyCapiCoinTransaction({ studentUid: ..., amount: ..., transactionType: ..., reason: ..., sourceId: ..., });

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await applyCapiCoinTransaction(dataConnect, applyCapiCoinTransactionVars);

console.log(data.user_update);
console.log(data.capiCoinTransaction_insert);

// Or, you can use the `Promise` API.
applyCapiCoinTransaction(applyCapiCoinTransactionVars).then((response) => {
  const data = response.data;
  console.log(data.user_update);
  console.log(data.capiCoinTransaction_insert);
});
```

### Using `ApplyCapiCoinTransaction`'s `MutationRef` function

```typescript
import { getDataConnect, executeMutation } from 'firebase/data-connect';
import { connectorConfig, applyCapiCoinTransactionRef, ApplyCapiCoinTransactionVariables } from '@money-rank/dataconnect';

// The `ApplyCapiCoinTransaction` mutation requires an argument of type `ApplyCapiCoinTransactionVariables`:
const applyCapiCoinTransactionVars: ApplyCapiCoinTransactionVariables = {
  studentUid: ..., 
  amount: ..., 
  transactionType: ..., 
  reason: ..., 
  sourceId: ..., // optional
};

// Call the `applyCapiCoinTransactionRef()` function to get a reference to the mutation.
const ref = applyCapiCoinTransactionRef(applyCapiCoinTransactionVars);
// Variables can be defined inline as well.
const ref = applyCapiCoinTransactionRef({ studentUid: ..., amount: ..., transactionType: ..., reason: ..., sourceId: ..., });

// You can also pass in a `DataConnect` instance to the `MutationRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = applyCapiCoinTransactionRef(dataConnect, applyCapiCoinTransactionVars);

// Call `executeMutation()` on the reference to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeMutation(ref);

console.log(data.user_update);
console.log(data.capiCoinTransaction_insert);

// Or, you can use the `Promise` API.
executeMutation(ref).then((response) => {
  const data = response.data;
  console.log(data.user_update);
  console.log(data.capiCoinTransaction_insert);
});
```

## UpsertEconomyConfig
You can execute the `UpsertEconomyConfig` mutation using the following action shortcut function, or by calling `executeMutation()` after calling the following `MutationRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
upsertEconomyConfig(vars: UpsertEconomyConfigVariables): MutationPromise<UpsertEconomyConfigData, UpsertEconomyConfigVariables>;

interface UpsertEconomyConfigRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (vars: UpsertEconomyConfigVariables): MutationRef<UpsertEconomyConfigData, UpsertEconomyConfigVariables>;
}
export const upsertEconomyConfigRef: UpsertEconomyConfigRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `MutationRef` function.
```typescript
upsertEconomyConfig(dc: DataConnect, vars: UpsertEconomyConfigVariables): MutationPromise<UpsertEconomyConfigData, UpsertEconomyConfigVariables>;

interface UpsertEconomyConfigRef {
  ...
  (dc: DataConnect, vars: UpsertEconomyConfigVariables): MutationRef<UpsertEconomyConfigData, UpsertEconomyConfigVariables>;
}
export const upsertEconomyConfigRef: UpsertEconomyConfigRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the upsertEconomyConfigRef:
```typescript
const name = upsertEconomyConfigRef.operationName;
console.log(name);
```

### Variables
The `UpsertEconomyConfig` mutation requires an argument of type `UpsertEconomyConfigVariables`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:

```typescript
export interface UpsertEconomyConfigVariables {
  firstContentReward: number;
  firstActivityReward: number;
  repeatActivityReward: number;
  rewardedRepeatLimitPerDay?: number | null;
  minimumRewardedAttemptIntervalSeconds: number;
  streakTier3Percent: number;
  streakTier5Percent: number;
  streakTier7Percent: number;
}
```
### Return Type
Recall that executing the `UpsertEconomyConfig` mutation returns a `MutationPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `UpsertEconomyConfigData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface UpsertEconomyConfigData {
  economyConfig_upsert: EconomyConfig_Key;
}
```
### Using `UpsertEconomyConfig`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, upsertEconomyConfig, UpsertEconomyConfigVariables } from '@money-rank/dataconnect';

// The `UpsertEconomyConfig` mutation requires an argument of type `UpsertEconomyConfigVariables`:
const upsertEconomyConfigVars: UpsertEconomyConfigVariables = {
  firstContentReward: ..., 
  firstActivityReward: ..., 
  repeatActivityReward: ..., 
  rewardedRepeatLimitPerDay: ..., // optional
  minimumRewardedAttemptIntervalSeconds: ..., 
  streakTier3Percent: ..., 
  streakTier5Percent: ..., 
  streakTier7Percent: ..., 
};

// Call the `upsertEconomyConfig()` function to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await upsertEconomyConfig(upsertEconomyConfigVars);
// Variables can be defined inline as well.
const { data } = await upsertEconomyConfig({ firstContentReward: ..., firstActivityReward: ..., repeatActivityReward: ..., rewardedRepeatLimitPerDay: ..., minimumRewardedAttemptIntervalSeconds: ..., streakTier3Percent: ..., streakTier5Percent: ..., streakTier7Percent: ..., });

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await upsertEconomyConfig(dataConnect, upsertEconomyConfigVars);

console.log(data.economyConfig_upsert);

// Or, you can use the `Promise` API.
upsertEconomyConfig(upsertEconomyConfigVars).then((response) => {
  const data = response.data;
  console.log(data.economyConfig_upsert);
});
```

### Using `UpsertEconomyConfig`'s `MutationRef` function

```typescript
import { getDataConnect, executeMutation } from 'firebase/data-connect';
import { connectorConfig, upsertEconomyConfigRef, UpsertEconomyConfigVariables } from '@money-rank/dataconnect';

// The `UpsertEconomyConfig` mutation requires an argument of type `UpsertEconomyConfigVariables`:
const upsertEconomyConfigVars: UpsertEconomyConfigVariables = {
  firstContentReward: ..., 
  firstActivityReward: ..., 
  repeatActivityReward: ..., 
  rewardedRepeatLimitPerDay: ..., // optional
  minimumRewardedAttemptIntervalSeconds: ..., 
  streakTier3Percent: ..., 
  streakTier5Percent: ..., 
  streakTier7Percent: ..., 
};

// Call the `upsertEconomyConfigRef()` function to get a reference to the mutation.
const ref = upsertEconomyConfigRef(upsertEconomyConfigVars);
// Variables can be defined inline as well.
const ref = upsertEconomyConfigRef({ firstContentReward: ..., firstActivityReward: ..., repeatActivityReward: ..., rewardedRepeatLimitPerDay: ..., minimumRewardedAttemptIntervalSeconds: ..., streakTier3Percent: ..., streakTier5Percent: ..., streakTier7Percent: ..., });

// You can also pass in a `DataConnect` instance to the `MutationRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = upsertEconomyConfigRef(dataConnect, upsertEconomyConfigVars);

// Call `executeMutation()` on the reference to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeMutation(ref);

console.log(data.economyConfig_upsert);

// Or, you can use the `Promise` API.
executeMutation(ref).then((response) => {
  const data = response.data;
  console.log(data.economyConfig_upsert);
});
```

## CreateCompetitionPeriod
You can execute the `CreateCompetitionPeriod` mutation using the following action shortcut function, or by calling `executeMutation()` after calling the following `MutationRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
createCompetitionPeriod(vars: CreateCompetitionPeriodVariables): MutationPromise<CreateCompetitionPeriodData, CreateCompetitionPeriodVariables>;

interface CreateCompetitionPeriodRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (vars: CreateCompetitionPeriodVariables): MutationRef<CreateCompetitionPeriodData, CreateCompetitionPeriodVariables>;
}
export const createCompetitionPeriodRef: CreateCompetitionPeriodRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `MutationRef` function.
```typescript
createCompetitionPeriod(dc: DataConnect, vars: CreateCompetitionPeriodVariables): MutationPromise<CreateCompetitionPeriodData, CreateCompetitionPeriodVariables>;

interface CreateCompetitionPeriodRef {
  ...
  (dc: DataConnect, vars: CreateCompetitionPeriodVariables): MutationRef<CreateCompetitionPeriodData, CreateCompetitionPeriodVariables>;
}
export const createCompetitionPeriodRef: CreateCompetitionPeriodRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the createCompetitionPeriodRef:
```typescript
const name = createCompetitionPeriodRef.operationName;
console.log(name);
```

### Variables
The `CreateCompetitionPeriod` mutation requires an argument of type `CreateCompetitionPeriodVariables`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:

```typescript
export interface CreateCompetitionPeriodVariables {
  periodId: UUIDString;
  name: string;
  startsAt: TimestampString;
  endsAt: TimestampString;
  status: CompetitionPeriodStatus;
}
```
### Return Type
Recall that executing the `CreateCompetitionPeriod` mutation returns a `MutationPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `CreateCompetitionPeriodData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface CreateCompetitionPeriodData {
  createdPeriod?: unknown | null;
}
```
### Using `CreateCompetitionPeriod`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, createCompetitionPeriod, CreateCompetitionPeriodVariables } from '@money-rank/dataconnect';

// The `CreateCompetitionPeriod` mutation requires an argument of type `CreateCompetitionPeriodVariables`:
const createCompetitionPeriodVars: CreateCompetitionPeriodVariables = {
  periodId: ..., 
  name: ..., 
  startsAt: ..., 
  endsAt: ..., 
  status: ..., 
};

// Call the `createCompetitionPeriod()` function to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await createCompetitionPeriod(createCompetitionPeriodVars);
// Variables can be defined inline as well.
const { data } = await createCompetitionPeriod({ periodId: ..., name: ..., startsAt: ..., endsAt: ..., status: ..., });

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await createCompetitionPeriod(dataConnect, createCompetitionPeriodVars);

console.log(data.createdPeriod);

// Or, you can use the `Promise` API.
createCompetitionPeriod(createCompetitionPeriodVars).then((response) => {
  const data = response.data;
  console.log(data.createdPeriod);
});
```

### Using `CreateCompetitionPeriod`'s `MutationRef` function

```typescript
import { getDataConnect, executeMutation } from 'firebase/data-connect';
import { connectorConfig, createCompetitionPeriodRef, CreateCompetitionPeriodVariables } from '@money-rank/dataconnect';

// The `CreateCompetitionPeriod` mutation requires an argument of type `CreateCompetitionPeriodVariables`:
const createCompetitionPeriodVars: CreateCompetitionPeriodVariables = {
  periodId: ..., 
  name: ..., 
  startsAt: ..., 
  endsAt: ..., 
  status: ..., 
};

// Call the `createCompetitionPeriodRef()` function to get a reference to the mutation.
const ref = createCompetitionPeriodRef(createCompetitionPeriodVars);
// Variables can be defined inline as well.
const ref = createCompetitionPeriodRef({ periodId: ..., name: ..., startsAt: ..., endsAt: ..., status: ..., });

// You can also pass in a `DataConnect` instance to the `MutationRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = createCompetitionPeriodRef(dataConnect, createCompetitionPeriodVars);

// Call `executeMutation()` on the reference to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeMutation(ref);

console.log(data.createdPeriod);

// Or, you can use the `Promise` API.
executeMutation(ref).then((response) => {
  const data = response.data;
  console.log(data.createdPeriod);
});
```

## UpdateCompetitionPeriodStatus
You can execute the `UpdateCompetitionPeriodStatus` mutation using the following action shortcut function, or by calling `executeMutation()` after calling the following `MutationRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
updateCompetitionPeriodStatus(vars: UpdateCompetitionPeriodStatusVariables): MutationPromise<UpdateCompetitionPeriodStatusData, UpdateCompetitionPeriodStatusVariables>;

interface UpdateCompetitionPeriodStatusRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (vars: UpdateCompetitionPeriodStatusVariables): MutationRef<UpdateCompetitionPeriodStatusData, UpdateCompetitionPeriodStatusVariables>;
}
export const updateCompetitionPeriodStatusRef: UpdateCompetitionPeriodStatusRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `MutationRef` function.
```typescript
updateCompetitionPeriodStatus(dc: DataConnect, vars: UpdateCompetitionPeriodStatusVariables): MutationPromise<UpdateCompetitionPeriodStatusData, UpdateCompetitionPeriodStatusVariables>;

interface UpdateCompetitionPeriodStatusRef {
  ...
  (dc: DataConnect, vars: UpdateCompetitionPeriodStatusVariables): MutationRef<UpdateCompetitionPeriodStatusData, UpdateCompetitionPeriodStatusVariables>;
}
export const updateCompetitionPeriodStatusRef: UpdateCompetitionPeriodStatusRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the updateCompetitionPeriodStatusRef:
```typescript
const name = updateCompetitionPeriodStatusRef.operationName;
console.log(name);
```

### Variables
The `UpdateCompetitionPeriodStatus` mutation requires an argument of type `UpdateCompetitionPeriodStatusVariables`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:

```typescript
export interface UpdateCompetitionPeriodStatusVariables {
  periodId: UUIDString;
  status: CompetitionPeriodStatus;
}
```
### Return Type
Recall that executing the `UpdateCompetitionPeriodStatus` mutation returns a `MutationPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `UpdateCompetitionPeriodStatusData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface UpdateCompetitionPeriodStatusData {
  updatedPeriod?: unknown | null;
}
```
### Using `UpdateCompetitionPeriodStatus`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, updateCompetitionPeriodStatus, UpdateCompetitionPeriodStatusVariables } from '@money-rank/dataconnect';

// The `UpdateCompetitionPeriodStatus` mutation requires an argument of type `UpdateCompetitionPeriodStatusVariables`:
const updateCompetitionPeriodStatusVars: UpdateCompetitionPeriodStatusVariables = {
  periodId: ..., 
  status: ..., 
};

// Call the `updateCompetitionPeriodStatus()` function to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await updateCompetitionPeriodStatus(updateCompetitionPeriodStatusVars);
// Variables can be defined inline as well.
const { data } = await updateCompetitionPeriodStatus({ periodId: ..., status: ..., });

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await updateCompetitionPeriodStatus(dataConnect, updateCompetitionPeriodStatusVars);

console.log(data.updatedPeriod);

// Or, you can use the `Promise` API.
updateCompetitionPeriodStatus(updateCompetitionPeriodStatusVars).then((response) => {
  const data = response.data;
  console.log(data.updatedPeriod);
});
```

### Using `UpdateCompetitionPeriodStatus`'s `MutationRef` function

```typescript
import { getDataConnect, executeMutation } from 'firebase/data-connect';
import { connectorConfig, updateCompetitionPeriodStatusRef, UpdateCompetitionPeriodStatusVariables } from '@money-rank/dataconnect';

// The `UpdateCompetitionPeriodStatus` mutation requires an argument of type `UpdateCompetitionPeriodStatusVariables`:
const updateCompetitionPeriodStatusVars: UpdateCompetitionPeriodStatusVariables = {
  periodId: ..., 
  status: ..., 
};

// Call the `updateCompetitionPeriodStatusRef()` function to get a reference to the mutation.
const ref = updateCompetitionPeriodStatusRef(updateCompetitionPeriodStatusVars);
// Variables can be defined inline as well.
const ref = updateCompetitionPeriodStatusRef({ periodId: ..., status: ..., });

// You can also pass in a `DataConnect` instance to the `MutationRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = updateCompetitionPeriodStatusRef(dataConnect, updateCompetitionPeriodStatusVars);

// Call `executeMutation()` on the reference to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeMutation(ref);

console.log(data.updatedPeriod);

// Or, you can use the `Promise` API.
executeMutation(ref).then((response) => {
  const data = response.data;
  console.log(data.updatedPeriod);
});
```

## CreateTeacherCompetitionPeriod
You can execute the `CreateTeacherCompetitionPeriod` mutation using the following action shortcut function, or by calling `executeMutation()` after calling the following `MutationRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
createTeacherCompetitionPeriod(vars: CreateTeacherCompetitionPeriodVariables): MutationPromise<CreateTeacherCompetitionPeriodData, CreateTeacherCompetitionPeriodVariables>;

interface CreateTeacherCompetitionPeriodRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (vars: CreateTeacherCompetitionPeriodVariables): MutationRef<CreateTeacherCompetitionPeriodData, CreateTeacherCompetitionPeriodVariables>;
}
export const createTeacherCompetitionPeriodRef: CreateTeacherCompetitionPeriodRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `MutationRef` function.
```typescript
createTeacherCompetitionPeriod(dc: DataConnect, vars: CreateTeacherCompetitionPeriodVariables): MutationPromise<CreateTeacherCompetitionPeriodData, CreateTeacherCompetitionPeriodVariables>;

interface CreateTeacherCompetitionPeriodRef {
  ...
  (dc: DataConnect, vars: CreateTeacherCompetitionPeriodVariables): MutationRef<CreateTeacherCompetitionPeriodData, CreateTeacherCompetitionPeriodVariables>;
}
export const createTeacherCompetitionPeriodRef: CreateTeacherCompetitionPeriodRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the createTeacherCompetitionPeriodRef:
```typescript
const name = createTeacherCompetitionPeriodRef.operationName;
console.log(name);
```

### Variables
The `CreateTeacherCompetitionPeriod` mutation requires an argument of type `CreateTeacherCompetitionPeriodVariables`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:

```typescript
export interface CreateTeacherCompetitionPeriodVariables {
  periodId: UUIDString;
  name: string;
  startsAt: TimestampString;
  endsAt: TimestampString;
  status: CompetitionPeriodStatus;
  actorUid: string;
}
```
### Return Type
Recall that executing the `CreateTeacherCompetitionPeriod` mutation returns a `MutationPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `CreateTeacherCompetitionPeriodData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface CreateTeacherCompetitionPeriodData {
  createdPeriod?: unknown | null;
}
```
### Using `CreateTeacherCompetitionPeriod`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, createTeacherCompetitionPeriod, CreateTeacherCompetitionPeriodVariables } from '@money-rank/dataconnect';

// The `CreateTeacherCompetitionPeriod` mutation requires an argument of type `CreateTeacherCompetitionPeriodVariables`:
const createTeacherCompetitionPeriodVars: CreateTeacherCompetitionPeriodVariables = {
  periodId: ..., 
  name: ..., 
  startsAt: ..., 
  endsAt: ..., 
  status: ..., 
  actorUid: ..., 
};

// Call the `createTeacherCompetitionPeriod()` function to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await createTeacherCompetitionPeriod(createTeacherCompetitionPeriodVars);
// Variables can be defined inline as well.
const { data } = await createTeacherCompetitionPeriod({ periodId: ..., name: ..., startsAt: ..., endsAt: ..., status: ..., actorUid: ..., });

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await createTeacherCompetitionPeriod(dataConnect, createTeacherCompetitionPeriodVars);

console.log(data.createdPeriod);

// Or, you can use the `Promise` API.
createTeacherCompetitionPeriod(createTeacherCompetitionPeriodVars).then((response) => {
  const data = response.data;
  console.log(data.createdPeriod);
});
```

### Using `CreateTeacherCompetitionPeriod`'s `MutationRef` function

```typescript
import { getDataConnect, executeMutation } from 'firebase/data-connect';
import { connectorConfig, createTeacherCompetitionPeriodRef, CreateTeacherCompetitionPeriodVariables } from '@money-rank/dataconnect';

// The `CreateTeacherCompetitionPeriod` mutation requires an argument of type `CreateTeacherCompetitionPeriodVariables`:
const createTeacherCompetitionPeriodVars: CreateTeacherCompetitionPeriodVariables = {
  periodId: ..., 
  name: ..., 
  startsAt: ..., 
  endsAt: ..., 
  status: ..., 
  actorUid: ..., 
};

// Call the `createTeacherCompetitionPeriodRef()` function to get a reference to the mutation.
const ref = createTeacherCompetitionPeriodRef(createTeacherCompetitionPeriodVars);
// Variables can be defined inline as well.
const ref = createTeacherCompetitionPeriodRef({ periodId: ..., name: ..., startsAt: ..., endsAt: ..., status: ..., actorUid: ..., });

// You can also pass in a `DataConnect` instance to the `MutationRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = createTeacherCompetitionPeriodRef(dataConnect, createTeacherCompetitionPeriodVars);

// Call `executeMutation()` on the reference to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeMutation(ref);

console.log(data.createdPeriod);

// Or, you can use the `Promise` API.
executeMutation(ref).then((response) => {
  const data = response.data;
  console.log(data.createdPeriod);
});
```

## UpdateTeacherCompetitionPeriod
You can execute the `UpdateTeacherCompetitionPeriod` mutation using the following action shortcut function, or by calling `executeMutation()` after calling the following `MutationRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
updateTeacherCompetitionPeriod(vars: UpdateTeacherCompetitionPeriodVariables): MutationPromise<UpdateTeacherCompetitionPeriodData, UpdateTeacherCompetitionPeriodVariables>;

interface UpdateTeacherCompetitionPeriodRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (vars: UpdateTeacherCompetitionPeriodVariables): MutationRef<UpdateTeacherCompetitionPeriodData, UpdateTeacherCompetitionPeriodVariables>;
}
export const updateTeacherCompetitionPeriodRef: UpdateTeacherCompetitionPeriodRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `MutationRef` function.
```typescript
updateTeacherCompetitionPeriod(dc: DataConnect, vars: UpdateTeacherCompetitionPeriodVariables): MutationPromise<UpdateTeacherCompetitionPeriodData, UpdateTeacherCompetitionPeriodVariables>;

interface UpdateTeacherCompetitionPeriodRef {
  ...
  (dc: DataConnect, vars: UpdateTeacherCompetitionPeriodVariables): MutationRef<UpdateTeacherCompetitionPeriodData, UpdateTeacherCompetitionPeriodVariables>;
}
export const updateTeacherCompetitionPeriodRef: UpdateTeacherCompetitionPeriodRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the updateTeacherCompetitionPeriodRef:
```typescript
const name = updateTeacherCompetitionPeriodRef.operationName;
console.log(name);
```

### Variables
The `UpdateTeacherCompetitionPeriod` mutation requires an argument of type `UpdateTeacherCompetitionPeriodVariables`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:

```typescript
export interface UpdateTeacherCompetitionPeriodVariables {
  periodId: UUIDString;
  name: string;
  startsAt: TimestampString;
  endsAt: TimestampString;
  actorUid: string;
}
```
### Return Type
Recall that executing the `UpdateTeacherCompetitionPeriod` mutation returns a `MutationPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `UpdateTeacherCompetitionPeriodData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface UpdateTeacherCompetitionPeriodData {
  updatedPeriod?: unknown | null;
}
```
### Using `UpdateTeacherCompetitionPeriod`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, updateTeacherCompetitionPeriod, UpdateTeacherCompetitionPeriodVariables } from '@money-rank/dataconnect';

// The `UpdateTeacherCompetitionPeriod` mutation requires an argument of type `UpdateTeacherCompetitionPeriodVariables`:
const updateTeacherCompetitionPeriodVars: UpdateTeacherCompetitionPeriodVariables = {
  periodId: ..., 
  name: ..., 
  startsAt: ..., 
  endsAt: ..., 
  actorUid: ..., 
};

// Call the `updateTeacherCompetitionPeriod()` function to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await updateTeacherCompetitionPeriod(updateTeacherCompetitionPeriodVars);
// Variables can be defined inline as well.
const { data } = await updateTeacherCompetitionPeriod({ periodId: ..., name: ..., startsAt: ..., endsAt: ..., actorUid: ..., });

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await updateTeacherCompetitionPeriod(dataConnect, updateTeacherCompetitionPeriodVars);

console.log(data.updatedPeriod);

// Or, you can use the `Promise` API.
updateTeacherCompetitionPeriod(updateTeacherCompetitionPeriodVars).then((response) => {
  const data = response.data;
  console.log(data.updatedPeriod);
});
```

### Using `UpdateTeacherCompetitionPeriod`'s `MutationRef` function

```typescript
import { getDataConnect, executeMutation } from 'firebase/data-connect';
import { connectorConfig, updateTeacherCompetitionPeriodRef, UpdateTeacherCompetitionPeriodVariables } from '@money-rank/dataconnect';

// The `UpdateTeacherCompetitionPeriod` mutation requires an argument of type `UpdateTeacherCompetitionPeriodVariables`:
const updateTeacherCompetitionPeriodVars: UpdateTeacherCompetitionPeriodVariables = {
  periodId: ..., 
  name: ..., 
  startsAt: ..., 
  endsAt: ..., 
  actorUid: ..., 
};

// Call the `updateTeacherCompetitionPeriodRef()` function to get a reference to the mutation.
const ref = updateTeacherCompetitionPeriodRef(updateTeacherCompetitionPeriodVars);
// Variables can be defined inline as well.
const ref = updateTeacherCompetitionPeriodRef({ periodId: ..., name: ..., startsAt: ..., endsAt: ..., actorUid: ..., });

// You can also pass in a `DataConnect` instance to the `MutationRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = updateTeacherCompetitionPeriodRef(dataConnect, updateTeacherCompetitionPeriodVars);

// Call `executeMutation()` on the reference to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeMutation(ref);

console.log(data.updatedPeriod);

// Or, you can use the `Promise` API.
executeMutation(ref).then((response) => {
  const data = response.data;
  console.log(data.updatedPeriod);
});
```

## SetTeacherCompetitionPeriodStatus
You can execute the `SetTeacherCompetitionPeriodStatus` mutation using the following action shortcut function, or by calling `executeMutation()` after calling the following `MutationRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
setTeacherCompetitionPeriodStatus(vars: SetTeacherCompetitionPeriodStatusVariables): MutationPromise<SetTeacherCompetitionPeriodStatusData, SetTeacherCompetitionPeriodStatusVariables>;

interface SetTeacherCompetitionPeriodStatusRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (vars: SetTeacherCompetitionPeriodStatusVariables): MutationRef<SetTeacherCompetitionPeriodStatusData, SetTeacherCompetitionPeriodStatusVariables>;
}
export const setTeacherCompetitionPeriodStatusRef: SetTeacherCompetitionPeriodStatusRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `MutationRef` function.
```typescript
setTeacherCompetitionPeriodStatus(dc: DataConnect, vars: SetTeacherCompetitionPeriodStatusVariables): MutationPromise<SetTeacherCompetitionPeriodStatusData, SetTeacherCompetitionPeriodStatusVariables>;

interface SetTeacherCompetitionPeriodStatusRef {
  ...
  (dc: DataConnect, vars: SetTeacherCompetitionPeriodStatusVariables): MutationRef<SetTeacherCompetitionPeriodStatusData, SetTeacherCompetitionPeriodStatusVariables>;
}
export const setTeacherCompetitionPeriodStatusRef: SetTeacherCompetitionPeriodStatusRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the setTeacherCompetitionPeriodStatusRef:
```typescript
const name = setTeacherCompetitionPeriodStatusRef.operationName;
console.log(name);
```

### Variables
The `SetTeacherCompetitionPeriodStatus` mutation requires an argument of type `SetTeacherCompetitionPeriodStatusVariables`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:

```typescript
export interface SetTeacherCompetitionPeriodStatusVariables {
  periodId: UUIDString;
  status: CompetitionPeriodStatus;
  actorUid: string;
}
```
### Return Type
Recall that executing the `SetTeacherCompetitionPeriodStatus` mutation returns a `MutationPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `SetTeacherCompetitionPeriodStatusData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface SetTeacherCompetitionPeriodStatusData {
  updatedPeriod?: unknown | null;
  compensatedUsers?: number | null;
  zeroedUsers?: number | null;
}
```
### Using `SetTeacherCompetitionPeriodStatus`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, setTeacherCompetitionPeriodStatus, SetTeacherCompetitionPeriodStatusVariables } from '@money-rank/dataconnect';

// The `SetTeacherCompetitionPeriodStatus` mutation requires an argument of type `SetTeacherCompetitionPeriodStatusVariables`:
const setTeacherCompetitionPeriodStatusVars: SetTeacherCompetitionPeriodStatusVariables = {
  periodId: ..., 
  status: ..., 
  actorUid: ..., 
};

// Call the `setTeacherCompetitionPeriodStatus()` function to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await setTeacherCompetitionPeriodStatus(setTeacherCompetitionPeriodStatusVars);
// Variables can be defined inline as well.
const { data } = await setTeacherCompetitionPeriodStatus({ periodId: ..., status: ..., actorUid: ..., });

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await setTeacherCompetitionPeriodStatus(dataConnect, setTeacherCompetitionPeriodStatusVars);

console.log(data.updatedPeriod);
console.log(data.compensatedUsers);
console.log(data.zeroedUsers);

// Or, you can use the `Promise` API.
setTeacherCompetitionPeriodStatus(setTeacherCompetitionPeriodStatusVars).then((response) => {
  const data = response.data;
  console.log(data.updatedPeriod);
  console.log(data.compensatedUsers);
  console.log(data.zeroedUsers);
});
```

### Using `SetTeacherCompetitionPeriodStatus`'s `MutationRef` function

```typescript
import { getDataConnect, executeMutation } from 'firebase/data-connect';
import { connectorConfig, setTeacherCompetitionPeriodStatusRef, SetTeacherCompetitionPeriodStatusVariables } from '@money-rank/dataconnect';

// The `SetTeacherCompetitionPeriodStatus` mutation requires an argument of type `SetTeacherCompetitionPeriodStatusVariables`:
const setTeacherCompetitionPeriodStatusVars: SetTeacherCompetitionPeriodStatusVariables = {
  periodId: ..., 
  status: ..., 
  actorUid: ..., 
};

// Call the `setTeacherCompetitionPeriodStatusRef()` function to get a reference to the mutation.
const ref = setTeacherCompetitionPeriodStatusRef(setTeacherCompetitionPeriodStatusVars);
// Variables can be defined inline as well.
const ref = setTeacherCompetitionPeriodStatusRef({ periodId: ..., status: ..., actorUid: ..., });

// You can also pass in a `DataConnect` instance to the `MutationRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = setTeacherCompetitionPeriodStatusRef(dataConnect, setTeacherCompetitionPeriodStatusVars);

// Call `executeMutation()` on the reference to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeMutation(ref);

console.log(data.updatedPeriod);
console.log(data.compensatedUsers);
console.log(data.zeroedUsers);

// Or, you can use the `Promise` API.
executeMutation(ref).then((response) => {
  const data = response.data;
  console.log(data.updatedPeriod);
  console.log(data.compensatedUsers);
  console.log(data.zeroedUsers);
});
```

## DeleteTeacherCompetitionPeriod
You can execute the `DeleteTeacherCompetitionPeriod` mutation using the following action shortcut function, or by calling `executeMutation()` after calling the following `MutationRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
deleteTeacherCompetitionPeriod(vars: DeleteTeacherCompetitionPeriodVariables): MutationPromise<DeleteTeacherCompetitionPeriodData, DeleteTeacherCompetitionPeriodVariables>;

interface DeleteTeacherCompetitionPeriodRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (vars: DeleteTeacherCompetitionPeriodVariables): MutationRef<DeleteTeacherCompetitionPeriodData, DeleteTeacherCompetitionPeriodVariables>;
}
export const deleteTeacherCompetitionPeriodRef: DeleteTeacherCompetitionPeriodRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `MutationRef` function.
```typescript
deleteTeacherCompetitionPeriod(dc: DataConnect, vars: DeleteTeacherCompetitionPeriodVariables): MutationPromise<DeleteTeacherCompetitionPeriodData, DeleteTeacherCompetitionPeriodVariables>;

interface DeleteTeacherCompetitionPeriodRef {
  ...
  (dc: DataConnect, vars: DeleteTeacherCompetitionPeriodVariables): MutationRef<DeleteTeacherCompetitionPeriodData, DeleteTeacherCompetitionPeriodVariables>;
}
export const deleteTeacherCompetitionPeriodRef: DeleteTeacherCompetitionPeriodRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the deleteTeacherCompetitionPeriodRef:
```typescript
const name = deleteTeacherCompetitionPeriodRef.operationName;
console.log(name);
```

### Variables
The `DeleteTeacherCompetitionPeriod` mutation requires an argument of type `DeleteTeacherCompetitionPeriodVariables`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:

```typescript
export interface DeleteTeacherCompetitionPeriodVariables {
  periodId: UUIDString;
  actorUid: string;
}
```
### Return Type
Recall that executing the `DeleteTeacherCompetitionPeriod` mutation returns a `MutationPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `DeleteTeacherCompetitionPeriodData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface DeleteTeacherCompetitionPeriodData {
  deletedPeriod?: unknown | null;
}
```
### Using `DeleteTeacherCompetitionPeriod`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, deleteTeacherCompetitionPeriod, DeleteTeacherCompetitionPeriodVariables } from '@money-rank/dataconnect';

// The `DeleteTeacherCompetitionPeriod` mutation requires an argument of type `DeleteTeacherCompetitionPeriodVariables`:
const deleteTeacherCompetitionPeriodVars: DeleteTeacherCompetitionPeriodVariables = {
  periodId: ..., 
  actorUid: ..., 
};

// Call the `deleteTeacherCompetitionPeriod()` function to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await deleteTeacherCompetitionPeriod(deleteTeacherCompetitionPeriodVars);
// Variables can be defined inline as well.
const { data } = await deleteTeacherCompetitionPeriod({ periodId: ..., actorUid: ..., });

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await deleteTeacherCompetitionPeriod(dataConnect, deleteTeacherCompetitionPeriodVars);

console.log(data.deletedPeriod);

// Or, you can use the `Promise` API.
deleteTeacherCompetitionPeriod(deleteTeacherCompetitionPeriodVars).then((response) => {
  const data = response.data;
  console.log(data.deletedPeriod);
});
```

### Using `DeleteTeacherCompetitionPeriod`'s `MutationRef` function

```typescript
import { getDataConnect, executeMutation } from 'firebase/data-connect';
import { connectorConfig, deleteTeacherCompetitionPeriodRef, DeleteTeacherCompetitionPeriodVariables } from '@money-rank/dataconnect';

// The `DeleteTeacherCompetitionPeriod` mutation requires an argument of type `DeleteTeacherCompetitionPeriodVariables`:
const deleteTeacherCompetitionPeriodVars: DeleteTeacherCompetitionPeriodVariables = {
  periodId: ..., 
  actorUid: ..., 
};

// Call the `deleteTeacherCompetitionPeriodRef()` function to get a reference to the mutation.
const ref = deleteTeacherCompetitionPeriodRef(deleteTeacherCompetitionPeriodVars);
// Variables can be defined inline as well.
const ref = deleteTeacherCompetitionPeriodRef({ periodId: ..., actorUid: ..., });

// You can also pass in a `DataConnect` instance to the `MutationRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = deleteTeacherCompetitionPeriodRef(dataConnect, deleteTeacherCompetitionPeriodVars);

// Call `executeMutation()` on the reference to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeMutation(ref);

console.log(data.deletedPeriod);

// Or, you can use the `Promise` API.
executeMutation(ref).then((response) => {
  const data = response.data;
  console.log(data.deletedPeriod);
});
```

## CreateAuthoritativeActivitySession
You can execute the `CreateAuthoritativeActivitySession` mutation using the following action shortcut function, or by calling `executeMutation()` after calling the following `MutationRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
createAuthoritativeActivitySession(vars: CreateAuthoritativeActivitySessionVariables): MutationPromise<CreateAuthoritativeActivitySessionData, CreateAuthoritativeActivitySessionVariables>;

interface CreateAuthoritativeActivitySessionRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (vars: CreateAuthoritativeActivitySessionVariables): MutationRef<CreateAuthoritativeActivitySessionData, CreateAuthoritativeActivitySessionVariables>;
}
export const createAuthoritativeActivitySessionRef: CreateAuthoritativeActivitySessionRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `MutationRef` function.
```typescript
createAuthoritativeActivitySession(dc: DataConnect, vars: CreateAuthoritativeActivitySessionVariables): MutationPromise<CreateAuthoritativeActivitySessionData, CreateAuthoritativeActivitySessionVariables>;

interface CreateAuthoritativeActivitySessionRef {
  ...
  (dc: DataConnect, vars: CreateAuthoritativeActivitySessionVariables): MutationRef<CreateAuthoritativeActivitySessionData, CreateAuthoritativeActivitySessionVariables>;
}
export const createAuthoritativeActivitySessionRef: CreateAuthoritativeActivitySessionRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the createAuthoritativeActivitySessionRef:
```typescript
const name = createAuthoritativeActivitySessionRef.operationName;
console.log(name);
```

### Variables
The `CreateAuthoritativeActivitySession` mutation requires an argument of type `CreateAuthoritativeActivitySessionVariables`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:

```typescript
export interface CreateAuthoritativeActivitySessionVariables {
  sessionId: UUIDString;
  studentUid: string;
  activityId: string;
  phaseNumber: number;
  variantId?: string | null;
  contentVersion: string;
  publicPayload: unknown;
  answerKey: unknown;
  expiresAt: TimestampString;
}
```
### Return Type
Recall that executing the `CreateAuthoritativeActivitySession` mutation returns a `MutationPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `CreateAuthoritativeActivitySessionData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface CreateAuthoritativeActivitySessionData {
  activitySession_insert: ActivitySession_Key;
}
```
### Using `CreateAuthoritativeActivitySession`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, createAuthoritativeActivitySession, CreateAuthoritativeActivitySessionVariables } from '@money-rank/dataconnect';

// The `CreateAuthoritativeActivitySession` mutation requires an argument of type `CreateAuthoritativeActivitySessionVariables`:
const createAuthoritativeActivitySessionVars: CreateAuthoritativeActivitySessionVariables = {
  sessionId: ..., 
  studentUid: ..., 
  activityId: ..., 
  phaseNumber: ..., 
  variantId: ..., // optional
  contentVersion: ..., 
  publicPayload: ..., 
  answerKey: ..., 
  expiresAt: ..., 
};

// Call the `createAuthoritativeActivitySession()` function to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await createAuthoritativeActivitySession(createAuthoritativeActivitySessionVars);
// Variables can be defined inline as well.
const { data } = await createAuthoritativeActivitySession({ sessionId: ..., studentUid: ..., activityId: ..., phaseNumber: ..., variantId: ..., contentVersion: ..., publicPayload: ..., answerKey: ..., expiresAt: ..., });

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await createAuthoritativeActivitySession(dataConnect, createAuthoritativeActivitySessionVars);

console.log(data.activitySession_insert);

// Or, you can use the `Promise` API.
createAuthoritativeActivitySession(createAuthoritativeActivitySessionVars).then((response) => {
  const data = response.data;
  console.log(data.activitySession_insert);
});
```

### Using `CreateAuthoritativeActivitySession`'s `MutationRef` function

```typescript
import { getDataConnect, executeMutation } from 'firebase/data-connect';
import { connectorConfig, createAuthoritativeActivitySessionRef, CreateAuthoritativeActivitySessionVariables } from '@money-rank/dataconnect';

// The `CreateAuthoritativeActivitySession` mutation requires an argument of type `CreateAuthoritativeActivitySessionVariables`:
const createAuthoritativeActivitySessionVars: CreateAuthoritativeActivitySessionVariables = {
  sessionId: ..., 
  studentUid: ..., 
  activityId: ..., 
  phaseNumber: ..., 
  variantId: ..., // optional
  contentVersion: ..., 
  publicPayload: ..., 
  answerKey: ..., 
  expiresAt: ..., 
};

// Call the `createAuthoritativeActivitySessionRef()` function to get a reference to the mutation.
const ref = createAuthoritativeActivitySessionRef(createAuthoritativeActivitySessionVars);
// Variables can be defined inline as well.
const ref = createAuthoritativeActivitySessionRef({ sessionId: ..., studentUid: ..., activityId: ..., phaseNumber: ..., variantId: ..., contentVersion: ..., publicPayload: ..., answerKey: ..., expiresAt: ..., });

// You can also pass in a `DataConnect` instance to the `MutationRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = createAuthoritativeActivitySessionRef(dataConnect, createAuthoritativeActivitySessionVars);

// Call `executeMutation()` on the reference to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeMutation(ref);

console.log(data.activitySession_insert);

// Or, you can use the `Promise` API.
executeMutation(ref).then((response) => {
  const data = response.data;
  console.log(data.activitySession_insert);
});
```

## MarkAuthoritativeActivitySessionSubmitted
You can execute the `MarkAuthoritativeActivitySessionSubmitted` mutation using the following action shortcut function, or by calling `executeMutation()` after calling the following `MutationRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
markAuthoritativeActivitySessionSubmitted(vars: MarkAuthoritativeActivitySessionSubmittedVariables): MutationPromise<MarkAuthoritativeActivitySessionSubmittedData, MarkAuthoritativeActivitySessionSubmittedVariables>;

interface MarkAuthoritativeActivitySessionSubmittedRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (vars: MarkAuthoritativeActivitySessionSubmittedVariables): MutationRef<MarkAuthoritativeActivitySessionSubmittedData, MarkAuthoritativeActivitySessionSubmittedVariables>;
}
export const markAuthoritativeActivitySessionSubmittedRef: MarkAuthoritativeActivitySessionSubmittedRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `MutationRef` function.
```typescript
markAuthoritativeActivitySessionSubmitted(dc: DataConnect, vars: MarkAuthoritativeActivitySessionSubmittedVariables): MutationPromise<MarkAuthoritativeActivitySessionSubmittedData, MarkAuthoritativeActivitySessionSubmittedVariables>;

interface MarkAuthoritativeActivitySessionSubmittedRef {
  ...
  (dc: DataConnect, vars: MarkAuthoritativeActivitySessionSubmittedVariables): MutationRef<MarkAuthoritativeActivitySessionSubmittedData, MarkAuthoritativeActivitySessionSubmittedVariables>;
}
export const markAuthoritativeActivitySessionSubmittedRef: MarkAuthoritativeActivitySessionSubmittedRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the markAuthoritativeActivitySessionSubmittedRef:
```typescript
const name = markAuthoritativeActivitySessionSubmittedRef.operationName;
console.log(name);
```

### Variables
The `MarkAuthoritativeActivitySessionSubmitted` mutation requires an argument of type `MarkAuthoritativeActivitySessionSubmittedVariables`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:

```typescript
export interface MarkAuthoritativeActivitySessionSubmittedVariables {
  sessionId: UUIDString;
  studentUid: string;
}
```
### Return Type
Recall that executing the `MarkAuthoritativeActivitySessionSubmitted` mutation returns a `MutationPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `MarkAuthoritativeActivitySessionSubmittedData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface MarkAuthoritativeActivitySessionSubmittedData {
  affectedRows?: number | null;
}
```
### Using `MarkAuthoritativeActivitySessionSubmitted`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, markAuthoritativeActivitySessionSubmitted, MarkAuthoritativeActivitySessionSubmittedVariables } from '@money-rank/dataconnect';

// The `MarkAuthoritativeActivitySessionSubmitted` mutation requires an argument of type `MarkAuthoritativeActivitySessionSubmittedVariables`:
const markAuthoritativeActivitySessionSubmittedVars: MarkAuthoritativeActivitySessionSubmittedVariables = {
  sessionId: ..., 
  studentUid: ..., 
};

// Call the `markAuthoritativeActivitySessionSubmitted()` function to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await markAuthoritativeActivitySessionSubmitted(markAuthoritativeActivitySessionSubmittedVars);
// Variables can be defined inline as well.
const { data } = await markAuthoritativeActivitySessionSubmitted({ sessionId: ..., studentUid: ..., });

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await markAuthoritativeActivitySessionSubmitted(dataConnect, markAuthoritativeActivitySessionSubmittedVars);

console.log(data.affectedRows);

// Or, you can use the `Promise` API.
markAuthoritativeActivitySessionSubmitted(markAuthoritativeActivitySessionSubmittedVars).then((response) => {
  const data = response.data;
  console.log(data.affectedRows);
});
```

### Using `MarkAuthoritativeActivitySessionSubmitted`'s `MutationRef` function

```typescript
import { getDataConnect, executeMutation } from 'firebase/data-connect';
import { connectorConfig, markAuthoritativeActivitySessionSubmittedRef, MarkAuthoritativeActivitySessionSubmittedVariables } from '@money-rank/dataconnect';

// The `MarkAuthoritativeActivitySessionSubmitted` mutation requires an argument of type `MarkAuthoritativeActivitySessionSubmittedVariables`:
const markAuthoritativeActivitySessionSubmittedVars: MarkAuthoritativeActivitySessionSubmittedVariables = {
  sessionId: ..., 
  studentUid: ..., 
};

// Call the `markAuthoritativeActivitySessionSubmittedRef()` function to get a reference to the mutation.
const ref = markAuthoritativeActivitySessionSubmittedRef(markAuthoritativeActivitySessionSubmittedVars);
// Variables can be defined inline as well.
const ref = markAuthoritativeActivitySessionSubmittedRef({ sessionId: ..., studentUid: ..., });

// You can also pass in a `DataConnect` instance to the `MutationRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = markAuthoritativeActivitySessionSubmittedRef(dataConnect, markAuthoritativeActivitySessionSubmittedVars);

// Call `executeMutation()` on the reference to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeMutation(ref);

console.log(data.affectedRows);

// Or, you can use the `Promise` API.
executeMutation(ref).then((response) => {
  const data = response.data;
  console.log(data.affectedRows);
});
```

## InitializeMyTrail
You can execute the `InitializeMyTrail` mutation using the following action shortcut function, or by calling `executeMutation()` after calling the following `MutationRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
initializeMyTrail(): MutationPromise<InitializeMyTrailData, undefined>;

interface InitializeMyTrailRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (): MutationRef<InitializeMyTrailData, undefined>;
}
export const initializeMyTrailRef: InitializeMyTrailRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `MutationRef` function.
```typescript
initializeMyTrail(dc: DataConnect): MutationPromise<InitializeMyTrailData, undefined>;

interface InitializeMyTrailRef {
  ...
  (dc: DataConnect): MutationRef<InitializeMyTrailData, undefined>;
}
export const initializeMyTrailRef: InitializeMyTrailRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the initializeMyTrailRef:
```typescript
const name = initializeMyTrailRef.operationName;
console.log(name);
```

### Variables
The `InitializeMyTrail` mutation has no variables.
### Return Type
Recall that executing the `InitializeMyTrail` mutation returns a `MutationPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `InitializeMyTrailData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface InitializeMyTrailData {
  affectedRows?: number | null;
}
```
### Using `InitializeMyTrail`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, initializeMyTrail } from '@money-rank/dataconnect';


// Call the `initializeMyTrail()` function to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await initializeMyTrail();

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await initializeMyTrail(dataConnect);

console.log(data.affectedRows);

// Or, you can use the `Promise` API.
initializeMyTrail().then((response) => {
  const data = response.data;
  console.log(data.affectedRows);
});
```

### Using `InitializeMyTrail`'s `MutationRef` function

```typescript
import { getDataConnect, executeMutation } from 'firebase/data-connect';
import { connectorConfig, initializeMyTrailRef } from '@money-rank/dataconnect';


// Call the `initializeMyTrailRef()` function to get a reference to the mutation.
const ref = initializeMyTrailRef();

// You can also pass in a `DataConnect` instance to the `MutationRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = initializeMyTrailRef(dataConnect);

// Call `executeMutation()` on the reference to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeMutation(ref);

console.log(data.affectedRows);

// Or, you can use the `Promise` API.
executeMutation(ref).then((response) => {
  const data = response.data;
  console.log(data.affectedRows);
});
```

## CompleteMyIntroduction
You can execute the `CompleteMyIntroduction` mutation using the following action shortcut function, or by calling `executeMutation()` after calling the following `MutationRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
completeMyIntroduction(): MutationPromise<CompleteMyIntroductionData, undefined>;

interface CompleteMyIntroductionRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (): MutationRef<CompleteMyIntroductionData, undefined>;
}
export const completeMyIntroductionRef: CompleteMyIntroductionRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `MutationRef` function.
```typescript
completeMyIntroduction(dc: DataConnect): MutationPromise<CompleteMyIntroductionData, undefined>;

interface CompleteMyIntroductionRef {
  ...
  (dc: DataConnect): MutationRef<CompleteMyIntroductionData, undefined>;
}
export const completeMyIntroductionRef: CompleteMyIntroductionRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the completeMyIntroductionRef:
```typescript
const name = completeMyIntroductionRef.operationName;
console.log(name);
```

### Variables
The `CompleteMyIntroduction` mutation has no variables.
### Return Type
Recall that executing the `CompleteMyIntroduction` mutation returns a `MutationPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `CompleteMyIntroductionData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface CompleteMyIntroductionData {
  affectedRows?: number | null;
}
```
### Using `CompleteMyIntroduction`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, completeMyIntroduction } from '@money-rank/dataconnect';


// Call the `completeMyIntroduction()` function to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await completeMyIntroduction();

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await completeMyIntroduction(dataConnect);

console.log(data.affectedRows);

// Or, you can use the `Promise` API.
completeMyIntroduction().then((response) => {
  const data = response.data;
  console.log(data.affectedRows);
});
```

### Using `CompleteMyIntroduction`'s `MutationRef` function

```typescript
import { getDataConnect, executeMutation } from 'firebase/data-connect';
import { connectorConfig, completeMyIntroductionRef } from '@money-rank/dataconnect';


// Call the `completeMyIntroductionRef()` function to get a reference to the mutation.
const ref = completeMyIntroductionRef();

// You can also pass in a `DataConnect` instance to the `MutationRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = completeMyIntroductionRef(dataConnect);

// Call `executeMutation()` on the reference to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeMutation(ref);

console.log(data.affectedRows);

// Or, you can use the `Promise` API.
executeMutation(ref).then((response) => {
  const data = response.data;
  console.log(data.affectedRows);
});
```

## CompleteMyCurrentPhaseContent
You can execute the `CompleteMyCurrentPhaseContent` mutation using the following action shortcut function, or by calling `executeMutation()` after calling the following `MutationRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
completeMyCurrentPhaseContent(vars: CompleteMyCurrentPhaseContentVariables): MutationPromise<CompleteMyCurrentPhaseContentData, CompleteMyCurrentPhaseContentVariables>;

interface CompleteMyCurrentPhaseContentRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (vars: CompleteMyCurrentPhaseContentVariables): MutationRef<CompleteMyCurrentPhaseContentData, CompleteMyCurrentPhaseContentVariables>;
}
export const completeMyCurrentPhaseContentRef: CompleteMyCurrentPhaseContentRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `MutationRef` function.
```typescript
completeMyCurrentPhaseContent(dc: DataConnect, vars: CompleteMyCurrentPhaseContentVariables): MutationPromise<CompleteMyCurrentPhaseContentData, CompleteMyCurrentPhaseContentVariables>;

interface CompleteMyCurrentPhaseContentRef {
  ...
  (dc: DataConnect, vars: CompleteMyCurrentPhaseContentVariables): MutationRef<CompleteMyCurrentPhaseContentData, CompleteMyCurrentPhaseContentVariables>;
}
export const completeMyCurrentPhaseContentRef: CompleteMyCurrentPhaseContentRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the completeMyCurrentPhaseContentRef:
```typescript
const name = completeMyCurrentPhaseContentRef.operationName;
console.log(name);
```

### Variables
The `CompleteMyCurrentPhaseContent` mutation requires an argument of type `CompleteMyCurrentPhaseContentVariables`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:

```typescript
export interface CompleteMyCurrentPhaseContentVariables {
  phaseNumber: number;
}
```
### Return Type
Recall that executing the `CompleteMyCurrentPhaseContent` mutation returns a `MutationPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `CompleteMyCurrentPhaseContentData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface CompleteMyCurrentPhaseContentData {
  affectedRows?: number | null;
}
```
### Using `CompleteMyCurrentPhaseContent`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, completeMyCurrentPhaseContent, CompleteMyCurrentPhaseContentVariables } from '@money-rank/dataconnect';

// The `CompleteMyCurrentPhaseContent` mutation requires an argument of type `CompleteMyCurrentPhaseContentVariables`:
const completeMyCurrentPhaseContentVars: CompleteMyCurrentPhaseContentVariables = {
  phaseNumber: ..., 
};

// Call the `completeMyCurrentPhaseContent()` function to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await completeMyCurrentPhaseContent(completeMyCurrentPhaseContentVars);
// Variables can be defined inline as well.
const { data } = await completeMyCurrentPhaseContent({ phaseNumber: ..., });

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await completeMyCurrentPhaseContent(dataConnect, completeMyCurrentPhaseContentVars);

console.log(data.affectedRows);

// Or, you can use the `Promise` API.
completeMyCurrentPhaseContent(completeMyCurrentPhaseContentVars).then((response) => {
  const data = response.data;
  console.log(data.affectedRows);
});
```

### Using `CompleteMyCurrentPhaseContent`'s `MutationRef` function

```typescript
import { getDataConnect, executeMutation } from 'firebase/data-connect';
import { connectorConfig, completeMyCurrentPhaseContentRef, CompleteMyCurrentPhaseContentVariables } from '@money-rank/dataconnect';

// The `CompleteMyCurrentPhaseContent` mutation requires an argument of type `CompleteMyCurrentPhaseContentVariables`:
const completeMyCurrentPhaseContentVars: CompleteMyCurrentPhaseContentVariables = {
  phaseNumber: ..., 
};

// Call the `completeMyCurrentPhaseContentRef()` function to get a reference to the mutation.
const ref = completeMyCurrentPhaseContentRef(completeMyCurrentPhaseContentVars);
// Variables can be defined inline as well.
const ref = completeMyCurrentPhaseContentRef({ phaseNumber: ..., });

// You can also pass in a `DataConnect` instance to the `MutationRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = completeMyCurrentPhaseContentRef(dataConnect, completeMyCurrentPhaseContentVars);

// Call `executeMutation()` on the reference to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeMutation(ref);

console.log(data.affectedRows);

// Or, you can use the `Promise` API.
executeMutation(ref).then((response) => {
  const data = response.data;
  console.log(data.affectedRows);
});
```

## RegisterMyCurrentPhaseAttempt
You can execute the `RegisterMyCurrentPhaseAttempt` mutation using the following action shortcut function, or by calling `executeMutation()` after calling the following `MutationRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
registerMyCurrentPhaseAttempt(vars: RegisterMyCurrentPhaseAttemptVariables): MutationPromise<RegisterMyCurrentPhaseAttemptData, RegisterMyCurrentPhaseAttemptVariables>;

interface RegisterMyCurrentPhaseAttemptRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (vars: RegisterMyCurrentPhaseAttemptVariables): MutationRef<RegisterMyCurrentPhaseAttemptData, RegisterMyCurrentPhaseAttemptVariables>;
}
export const registerMyCurrentPhaseAttemptRef: RegisterMyCurrentPhaseAttemptRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `MutationRef` function.
```typescript
registerMyCurrentPhaseAttempt(dc: DataConnect, vars: RegisterMyCurrentPhaseAttemptVariables): MutationPromise<RegisterMyCurrentPhaseAttemptData, RegisterMyCurrentPhaseAttemptVariables>;

interface RegisterMyCurrentPhaseAttemptRef {
  ...
  (dc: DataConnect, vars: RegisterMyCurrentPhaseAttemptVariables): MutationRef<RegisterMyCurrentPhaseAttemptData, RegisterMyCurrentPhaseAttemptVariables>;
}
export const registerMyCurrentPhaseAttemptRef: RegisterMyCurrentPhaseAttemptRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the registerMyCurrentPhaseAttemptRef:
```typescript
const name = registerMyCurrentPhaseAttemptRef.operationName;
console.log(name);
```

### Variables
The `RegisterMyCurrentPhaseAttempt` mutation requires an argument of type `RegisterMyCurrentPhaseAttemptVariables`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:

```typescript
export interface RegisterMyCurrentPhaseAttemptVariables {
  attemptId: UUIDString;
  sessionId: UUIDString;
  studentUid: string;
  activityId: string;
  phaseNumber: number;
  score: number;
  correctAnswers: number;
  wrongAnswers: number;
}
```
### Return Type
Recall that executing the `RegisterMyCurrentPhaseAttempt` mutation returns a `MutationPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `RegisterMyCurrentPhaseAttemptData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface RegisterMyCurrentPhaseAttemptData {
  affectedRows?: number | null;
}
```
### Using `RegisterMyCurrentPhaseAttempt`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, registerMyCurrentPhaseAttempt, RegisterMyCurrentPhaseAttemptVariables } from '@money-rank/dataconnect';

// The `RegisterMyCurrentPhaseAttempt` mutation requires an argument of type `RegisterMyCurrentPhaseAttemptVariables`:
const registerMyCurrentPhaseAttemptVars: RegisterMyCurrentPhaseAttemptVariables = {
  attemptId: ..., 
  sessionId: ..., 
  studentUid: ..., 
  activityId: ..., 
  phaseNumber: ..., 
  score: ..., 
  correctAnswers: ..., 
  wrongAnswers: ..., 
};

// Call the `registerMyCurrentPhaseAttempt()` function to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await registerMyCurrentPhaseAttempt(registerMyCurrentPhaseAttemptVars);
// Variables can be defined inline as well.
const { data } = await registerMyCurrentPhaseAttempt({ attemptId: ..., sessionId: ..., studentUid: ..., activityId: ..., phaseNumber: ..., score: ..., correctAnswers: ..., wrongAnswers: ..., });

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await registerMyCurrentPhaseAttempt(dataConnect, registerMyCurrentPhaseAttemptVars);

console.log(data.affectedRows);

// Or, you can use the `Promise` API.
registerMyCurrentPhaseAttempt(registerMyCurrentPhaseAttemptVars).then((response) => {
  const data = response.data;
  console.log(data.affectedRows);
});
```

### Using `RegisterMyCurrentPhaseAttempt`'s `MutationRef` function

```typescript
import { getDataConnect, executeMutation } from 'firebase/data-connect';
import { connectorConfig, registerMyCurrentPhaseAttemptRef, RegisterMyCurrentPhaseAttemptVariables } from '@money-rank/dataconnect';

// The `RegisterMyCurrentPhaseAttempt` mutation requires an argument of type `RegisterMyCurrentPhaseAttemptVariables`:
const registerMyCurrentPhaseAttemptVars: RegisterMyCurrentPhaseAttemptVariables = {
  attemptId: ..., 
  sessionId: ..., 
  studentUid: ..., 
  activityId: ..., 
  phaseNumber: ..., 
  score: ..., 
  correctAnswers: ..., 
  wrongAnswers: ..., 
};

// Call the `registerMyCurrentPhaseAttemptRef()` function to get a reference to the mutation.
const ref = registerMyCurrentPhaseAttemptRef(registerMyCurrentPhaseAttemptVars);
// Variables can be defined inline as well.
const ref = registerMyCurrentPhaseAttemptRef({ attemptId: ..., sessionId: ..., studentUid: ..., activityId: ..., phaseNumber: ..., score: ..., correctAnswers: ..., wrongAnswers: ..., });

// You can also pass in a `DataConnect` instance to the `MutationRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = registerMyCurrentPhaseAttemptRef(dataConnect, registerMyCurrentPhaseAttemptVars);

// Call `executeMutation()` on the reference to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeMutation(ref);

console.log(data.affectedRows);

// Or, you can use the `Promise` API.
executeMutation(ref).then((response) => {
  const data = response.data;
  console.log(data.affectedRows);
});
```

## CompleteMyCurrentPhase
You can execute the `CompleteMyCurrentPhase` mutation using the following action shortcut function, or by calling `executeMutation()` after calling the following `MutationRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
completeMyCurrentPhase(vars: CompleteMyCurrentPhaseVariables): MutationPromise<CompleteMyCurrentPhaseData, CompleteMyCurrentPhaseVariables>;

interface CompleteMyCurrentPhaseRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (vars: CompleteMyCurrentPhaseVariables): MutationRef<CompleteMyCurrentPhaseData, CompleteMyCurrentPhaseVariables>;
}
export const completeMyCurrentPhaseRef: CompleteMyCurrentPhaseRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `MutationRef` function.
```typescript
completeMyCurrentPhase(dc: DataConnect, vars: CompleteMyCurrentPhaseVariables): MutationPromise<CompleteMyCurrentPhaseData, CompleteMyCurrentPhaseVariables>;

interface CompleteMyCurrentPhaseRef {
  ...
  (dc: DataConnect, vars: CompleteMyCurrentPhaseVariables): MutationRef<CompleteMyCurrentPhaseData, CompleteMyCurrentPhaseVariables>;
}
export const completeMyCurrentPhaseRef: CompleteMyCurrentPhaseRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the completeMyCurrentPhaseRef:
```typescript
const name = completeMyCurrentPhaseRef.operationName;
console.log(name);
```

### Variables
The `CompleteMyCurrentPhase` mutation requires an argument of type `CompleteMyCurrentPhaseVariables`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:

```typescript
export interface CompleteMyCurrentPhaseVariables {
  attemptId: UUIDString;
  sessionId: UUIDString;
  studentUid: string;
  activityId: string;
  phaseNumber: number;
  score: number;
  correctAnswers: number;
  wrongAnswers: number;
}
```
### Return Type
Recall that executing the `CompleteMyCurrentPhase` mutation returns a `MutationPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `CompleteMyCurrentPhaseData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface CompleteMyCurrentPhaseData {
  affectedRows?: number | null;
}
```
### Using `CompleteMyCurrentPhase`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, completeMyCurrentPhase, CompleteMyCurrentPhaseVariables } from '@money-rank/dataconnect';

// The `CompleteMyCurrentPhase` mutation requires an argument of type `CompleteMyCurrentPhaseVariables`:
const completeMyCurrentPhaseVars: CompleteMyCurrentPhaseVariables = {
  attemptId: ..., 
  sessionId: ..., 
  studentUid: ..., 
  activityId: ..., 
  phaseNumber: ..., 
  score: ..., 
  correctAnswers: ..., 
  wrongAnswers: ..., 
};

// Call the `completeMyCurrentPhase()` function to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await completeMyCurrentPhase(completeMyCurrentPhaseVars);
// Variables can be defined inline as well.
const { data } = await completeMyCurrentPhase({ attemptId: ..., sessionId: ..., studentUid: ..., activityId: ..., phaseNumber: ..., score: ..., correctAnswers: ..., wrongAnswers: ..., });

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await completeMyCurrentPhase(dataConnect, completeMyCurrentPhaseVars);

console.log(data.affectedRows);

// Or, you can use the `Promise` API.
completeMyCurrentPhase(completeMyCurrentPhaseVars).then((response) => {
  const data = response.data;
  console.log(data.affectedRows);
});
```

### Using `CompleteMyCurrentPhase`'s `MutationRef` function

```typescript
import { getDataConnect, executeMutation } from 'firebase/data-connect';
import { connectorConfig, completeMyCurrentPhaseRef, CompleteMyCurrentPhaseVariables } from '@money-rank/dataconnect';

// The `CompleteMyCurrentPhase` mutation requires an argument of type `CompleteMyCurrentPhaseVariables`:
const completeMyCurrentPhaseVars: CompleteMyCurrentPhaseVariables = {
  attemptId: ..., 
  sessionId: ..., 
  studentUid: ..., 
  activityId: ..., 
  phaseNumber: ..., 
  score: ..., 
  correctAnswers: ..., 
  wrongAnswers: ..., 
};

// Call the `completeMyCurrentPhaseRef()` function to get a reference to the mutation.
const ref = completeMyCurrentPhaseRef(completeMyCurrentPhaseVars);
// Variables can be defined inline as well.
const ref = completeMyCurrentPhaseRef({ attemptId: ..., sessionId: ..., studentUid: ..., activityId: ..., phaseNumber: ..., score: ..., correctAnswers: ..., wrongAnswers: ..., });

// You can also pass in a `DataConnect` instance to the `MutationRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = completeMyCurrentPhaseRef(dataConnect, completeMyCurrentPhaseVars);

// Call `executeMutation()` on the reference to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeMutation(ref);

console.log(data.affectedRows);

// Or, you can use the `Promise` API.
executeMutation(ref).then((response) => {
  const data = response.data;
  console.log(data.affectedRows);
});
```

## ExpireTestRuns
You can execute the `ExpireTestRuns` mutation using the following action shortcut function, or by calling `executeMutation()` after calling the following `MutationRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
expireTestRuns(): MutationPromise<ExpireTestRunsData, undefined>;

interface ExpireTestRunsRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (): MutationRef<ExpireTestRunsData, undefined>;
}
export const expireTestRunsRef: ExpireTestRunsRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `MutationRef` function.
```typescript
expireTestRuns(dc: DataConnect): MutationPromise<ExpireTestRunsData, undefined>;

interface ExpireTestRunsRef {
  ...
  (dc: DataConnect): MutationRef<ExpireTestRunsData, undefined>;
}
export const expireTestRunsRef: ExpireTestRunsRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the expireTestRunsRef:
```typescript
const name = expireTestRunsRef.operationName;
console.log(name);
```

### Variables
The `ExpireTestRuns` mutation has no variables.
### Return Type
Recall that executing the `ExpireTestRuns` mutation returns a `MutationPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `ExpireTestRunsData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface ExpireTestRunsData {
  affectedRows?: number | null;
}
```
### Using `ExpireTestRuns`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, expireTestRuns } from '@money-rank/dataconnect';


// Call the `expireTestRuns()` function to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await expireTestRuns();

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await expireTestRuns(dataConnect);

console.log(data.affectedRows);

// Or, you can use the `Promise` API.
expireTestRuns().then((response) => {
  const data = response.data;
  console.log(data.affectedRows);
});
```

### Using `ExpireTestRuns`'s `MutationRef` function

```typescript
import { getDataConnect, executeMutation } from 'firebase/data-connect';
import { connectorConfig, expireTestRunsRef } from '@money-rank/dataconnect';


// Call the `expireTestRunsRef()` function to get a reference to the mutation.
const ref = expireTestRunsRef();

// You can also pass in a `DataConnect` instance to the `MutationRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = expireTestRunsRef(dataConnect);

// Call `executeMutation()` on the reference to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeMutation(ref);

console.log(data.affectedRows);

// Or, you can use the `Promise` API.
executeMutation(ref).then((response) => {
  const data = response.data;
  console.log(data.affectedRows);
});
```

## ActivateTeacherTestRun
You can execute the `ActivateTeacherTestRun` mutation using the following action shortcut function, or by calling `executeMutation()` after calling the following `MutationRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
activateTeacherTestRun(vars: ActivateTeacherTestRunVariables): MutationPromise<ActivateTeacherTestRunData, ActivateTeacherTestRunVariables>;

interface ActivateTeacherTestRunRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (vars: ActivateTeacherTestRunVariables): MutationRef<ActivateTeacherTestRunData, ActivateTeacherTestRunVariables>;
}
export const activateTeacherTestRunRef: ActivateTeacherTestRunRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `MutationRef` function.
```typescript
activateTeacherTestRun(dc: DataConnect, vars: ActivateTeacherTestRunVariables): MutationPromise<ActivateTeacherTestRunData, ActivateTeacherTestRunVariables>;

interface ActivateTeacherTestRunRef {
  ...
  (dc: DataConnect, vars: ActivateTeacherTestRunVariables): MutationRef<ActivateTeacherTestRunData, ActivateTeacherTestRunVariables>;
}
export const activateTeacherTestRunRef: ActivateTeacherTestRunRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the activateTeacherTestRunRef:
```typescript
const name = activateTeacherTestRunRef.operationName;
console.log(name);
```

### Variables
The `ActivateTeacherTestRun` mutation requires an argument of type `ActivateTeacherTestRunVariables`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:

```typescript
export interface ActivateTeacherTestRunVariables {
  testRunId: UUIDString;
  durationMinutes: number;
  actorUid: string;
}
```
### Return Type
Recall that executing the `ActivateTeacherTestRun` mutation returns a `MutationPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `ActivateTeacherTestRunData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface ActivateTeacherTestRunData {
  affectedRows?: number | null;
}
```
### Using `ActivateTeacherTestRun`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, activateTeacherTestRun, ActivateTeacherTestRunVariables } from '@money-rank/dataconnect';

// The `ActivateTeacherTestRun` mutation requires an argument of type `ActivateTeacherTestRunVariables`:
const activateTeacherTestRunVars: ActivateTeacherTestRunVariables = {
  testRunId: ..., 
  durationMinutes: ..., 
  actorUid: ..., 
};

// Call the `activateTeacherTestRun()` function to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await activateTeacherTestRun(activateTeacherTestRunVars);
// Variables can be defined inline as well.
const { data } = await activateTeacherTestRun({ testRunId: ..., durationMinutes: ..., actorUid: ..., });

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await activateTeacherTestRun(dataConnect, activateTeacherTestRunVars);

console.log(data.affectedRows);

// Or, you can use the `Promise` API.
activateTeacherTestRun(activateTeacherTestRunVars).then((response) => {
  const data = response.data;
  console.log(data.affectedRows);
});
```

### Using `ActivateTeacherTestRun`'s `MutationRef` function

```typescript
import { getDataConnect, executeMutation } from 'firebase/data-connect';
import { connectorConfig, activateTeacherTestRunRef, ActivateTeacherTestRunVariables } from '@money-rank/dataconnect';

// The `ActivateTeacherTestRun` mutation requires an argument of type `ActivateTeacherTestRunVariables`:
const activateTeacherTestRunVars: ActivateTeacherTestRunVariables = {
  testRunId: ..., 
  durationMinutes: ..., 
  actorUid: ..., 
};

// Call the `activateTeacherTestRunRef()` function to get a reference to the mutation.
const ref = activateTeacherTestRunRef(activateTeacherTestRunVars);
// Variables can be defined inline as well.
const ref = activateTeacherTestRunRef({ testRunId: ..., durationMinutes: ..., actorUid: ..., });

// You can also pass in a `DataConnect` instance to the `MutationRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = activateTeacherTestRunRef(dataConnect, activateTeacherTestRunVars);

// Call `executeMutation()` on the reference to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeMutation(ref);

console.log(data.affectedRows);

// Or, you can use the `Promise` API.
executeMutation(ref).then((response) => {
  const data = response.data;
  console.log(data.affectedRows);
});
```

## EndTeacherTestRun
You can execute the `EndTeacherTestRun` mutation using the following action shortcut function, or by calling `executeMutation()` after calling the following `MutationRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
endTeacherTestRun(vars: EndTeacherTestRunVariables): MutationPromise<EndTeacherTestRunData, EndTeacherTestRunVariables>;

interface EndTeacherTestRunRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (vars: EndTeacherTestRunVariables): MutationRef<EndTeacherTestRunData, EndTeacherTestRunVariables>;
}
export const endTeacherTestRunRef: EndTeacherTestRunRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `MutationRef` function.
```typescript
endTeacherTestRun(dc: DataConnect, vars: EndTeacherTestRunVariables): MutationPromise<EndTeacherTestRunData, EndTeacherTestRunVariables>;

interface EndTeacherTestRunRef {
  ...
  (dc: DataConnect, vars: EndTeacherTestRunVariables): MutationRef<EndTeacherTestRunData, EndTeacherTestRunVariables>;
}
export const endTeacherTestRunRef: EndTeacherTestRunRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the endTeacherTestRunRef:
```typescript
const name = endTeacherTestRunRef.operationName;
console.log(name);
```

### Variables
The `EndTeacherTestRun` mutation requires an argument of type `EndTeacherTestRunVariables`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:

```typescript
export interface EndTeacherTestRunVariables {
  testRunId: UUIDString;
  actorUid: string;
}
```
### Return Type
Recall that executing the `EndTeacherTestRun` mutation returns a `MutationPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `EndTeacherTestRunData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface EndTeacherTestRunData {
  affectedRows?: number | null;
}
```
### Using `EndTeacherTestRun`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, endTeacherTestRun, EndTeacherTestRunVariables } from '@money-rank/dataconnect';

// The `EndTeacherTestRun` mutation requires an argument of type `EndTeacherTestRunVariables`:
const endTeacherTestRunVars: EndTeacherTestRunVariables = {
  testRunId: ..., 
  actorUid: ..., 
};

// Call the `endTeacherTestRun()` function to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await endTeacherTestRun(endTeacherTestRunVars);
// Variables can be defined inline as well.
const { data } = await endTeacherTestRun({ testRunId: ..., actorUid: ..., });

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await endTeacherTestRun(dataConnect, endTeacherTestRunVars);

console.log(data.affectedRows);

// Or, you can use the `Promise` API.
endTeacherTestRun(endTeacherTestRunVars).then((response) => {
  const data = response.data;
  console.log(data.affectedRows);
});
```

### Using `EndTeacherTestRun`'s `MutationRef` function

```typescript
import { getDataConnect, executeMutation } from 'firebase/data-connect';
import { connectorConfig, endTeacherTestRunRef, EndTeacherTestRunVariables } from '@money-rank/dataconnect';

// The `EndTeacherTestRun` mutation requires an argument of type `EndTeacherTestRunVariables`:
const endTeacherTestRunVars: EndTeacherTestRunVariables = {
  testRunId: ..., 
  actorUid: ..., 
};

// Call the `endTeacherTestRunRef()` function to get a reference to the mutation.
const ref = endTeacherTestRunRef(endTeacherTestRunVars);
// Variables can be defined inline as well.
const ref = endTeacherTestRunRef({ testRunId: ..., actorUid: ..., });

// You can also pass in a `DataConnect` instance to the `MutationRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = endTeacherTestRunRef(dataConnect, endTeacherTestRunVars);

// Call `executeMutation()` on the reference to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeMutation(ref);

console.log(data.affectedRows);

// Or, you can use the `Promise` API.
executeMutation(ref).then((response) => {
  const data = response.data;
  console.log(data.affectedRows);
});
```

## CleanTeacherTestRun
You can execute the `CleanTeacherTestRun` mutation using the following action shortcut function, or by calling `executeMutation()` after calling the following `MutationRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
cleanTeacherTestRun(vars: CleanTeacherTestRunVariables): MutationPromise<CleanTeacherTestRunData, CleanTeacherTestRunVariables>;

interface CleanTeacherTestRunRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (vars: CleanTeacherTestRunVariables): MutationRef<CleanTeacherTestRunData, CleanTeacherTestRunVariables>;
}
export const cleanTeacherTestRunRef: CleanTeacherTestRunRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `MutationRef` function.
```typescript
cleanTeacherTestRun(dc: DataConnect, vars: CleanTeacherTestRunVariables): MutationPromise<CleanTeacherTestRunData, CleanTeacherTestRunVariables>;

interface CleanTeacherTestRunRef {
  ...
  (dc: DataConnect, vars: CleanTeacherTestRunVariables): MutationRef<CleanTeacherTestRunData, CleanTeacherTestRunVariables>;
}
export const cleanTeacherTestRunRef: CleanTeacherTestRunRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the cleanTeacherTestRunRef:
```typescript
const name = cleanTeacherTestRunRef.operationName;
console.log(name);
```

### Variables
The `CleanTeacherTestRun` mutation requires an argument of type `CleanTeacherTestRunVariables`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:

```typescript
export interface CleanTeacherTestRunVariables {
  testRunId: UUIDString;
  actorUid: string;
}
```
### Return Type
Recall that executing the `CleanTeacherTestRun` mutation returns a `MutationPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `CleanTeacherTestRunData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface CleanTeacherTestRunData {
  affectedRows?: number | null;
}
```
### Using `CleanTeacherTestRun`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, cleanTeacherTestRun, CleanTeacherTestRunVariables } from '@money-rank/dataconnect';

// The `CleanTeacherTestRun` mutation requires an argument of type `CleanTeacherTestRunVariables`:
const cleanTeacherTestRunVars: CleanTeacherTestRunVariables = {
  testRunId: ..., 
  actorUid: ..., 
};

// Call the `cleanTeacherTestRun()` function to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await cleanTeacherTestRun(cleanTeacherTestRunVars);
// Variables can be defined inline as well.
const { data } = await cleanTeacherTestRun({ testRunId: ..., actorUid: ..., });

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await cleanTeacherTestRun(dataConnect, cleanTeacherTestRunVars);

console.log(data.affectedRows);

// Or, you can use the `Promise` API.
cleanTeacherTestRun(cleanTeacherTestRunVars).then((response) => {
  const data = response.data;
  console.log(data.affectedRows);
});
```

### Using `CleanTeacherTestRun`'s `MutationRef` function

```typescript
import { getDataConnect, executeMutation } from 'firebase/data-connect';
import { connectorConfig, cleanTeacherTestRunRef, CleanTeacherTestRunVariables } from '@money-rank/dataconnect';

// The `CleanTeacherTestRun` mutation requires an argument of type `CleanTeacherTestRunVariables`:
const cleanTeacherTestRunVars: CleanTeacherTestRunVariables = {
  testRunId: ..., 
  actorUid: ..., 
};

// Call the `cleanTeacherTestRunRef()` function to get a reference to the mutation.
const ref = cleanTeacherTestRunRef(cleanTeacherTestRunVars);
// Variables can be defined inline as well.
const ref = cleanTeacherTestRunRef({ testRunId: ..., actorUid: ..., });

// You can also pass in a `DataConnect` instance to the `MutationRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = cleanTeacherTestRunRef(dataConnect, cleanTeacherTestRunVars);

// Call `executeMutation()` on the reference to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeMutation(ref);

console.log(data.affectedRows);

// Or, you can use the `Promise` API.
executeMutation(ref).then((response) => {
  const data = response.data;
  console.log(data.affectedRows);
});
```

## CreateTestActivitySession
You can execute the `CreateTestActivitySession` mutation using the following action shortcut function, or by calling `executeMutation()` after calling the following `MutationRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
createTestActivitySession(vars: CreateTestActivitySessionVariables): MutationPromise<CreateTestActivitySessionData, CreateTestActivitySessionVariables>;

interface CreateTestActivitySessionRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (vars: CreateTestActivitySessionVariables): MutationRef<CreateTestActivitySessionData, CreateTestActivitySessionVariables>;
}
export const createTestActivitySessionRef: CreateTestActivitySessionRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `MutationRef` function.
```typescript
createTestActivitySession(dc: DataConnect, vars: CreateTestActivitySessionVariables): MutationPromise<CreateTestActivitySessionData, CreateTestActivitySessionVariables>;

interface CreateTestActivitySessionRef {
  ...
  (dc: DataConnect, vars: CreateTestActivitySessionVariables): MutationRef<CreateTestActivitySessionData, CreateTestActivitySessionVariables>;
}
export const createTestActivitySessionRef: CreateTestActivitySessionRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the createTestActivitySessionRef:
```typescript
const name = createTestActivitySessionRef.operationName;
console.log(name);
```

### Variables
The `CreateTestActivitySession` mutation requires an argument of type `CreateTestActivitySessionVariables`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:

```typescript
export interface CreateTestActivitySessionVariables {
  sessionId: UUIDString;
  testRunId: UUIDString;
  actorUid: string;
  activityId: string;
  phaseNumber: number;
  variantId?: string | null;
  contentVersion: string;
  publicPayload: unknown;
  answerKey: unknown;
  expiresAt: TimestampString;
}
```
### Return Type
Recall that executing the `CreateTestActivitySession` mutation returns a `MutationPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `CreateTestActivitySessionData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface CreateTestActivitySessionData {
  affectedRows?: number | null;
}
```
### Using `CreateTestActivitySession`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, createTestActivitySession, CreateTestActivitySessionVariables } from '@money-rank/dataconnect';

// The `CreateTestActivitySession` mutation requires an argument of type `CreateTestActivitySessionVariables`:
const createTestActivitySessionVars: CreateTestActivitySessionVariables = {
  sessionId: ..., 
  testRunId: ..., 
  actorUid: ..., 
  activityId: ..., 
  phaseNumber: ..., 
  variantId: ..., // optional
  contentVersion: ..., 
  publicPayload: ..., 
  answerKey: ..., 
  expiresAt: ..., 
};

// Call the `createTestActivitySession()` function to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await createTestActivitySession(createTestActivitySessionVars);
// Variables can be defined inline as well.
const { data } = await createTestActivitySession({ sessionId: ..., testRunId: ..., actorUid: ..., activityId: ..., phaseNumber: ..., variantId: ..., contentVersion: ..., publicPayload: ..., answerKey: ..., expiresAt: ..., });

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await createTestActivitySession(dataConnect, createTestActivitySessionVars);

console.log(data.affectedRows);

// Or, you can use the `Promise` API.
createTestActivitySession(createTestActivitySessionVars).then((response) => {
  const data = response.data;
  console.log(data.affectedRows);
});
```

### Using `CreateTestActivitySession`'s `MutationRef` function

```typescript
import { getDataConnect, executeMutation } from 'firebase/data-connect';
import { connectorConfig, createTestActivitySessionRef, CreateTestActivitySessionVariables } from '@money-rank/dataconnect';

// The `CreateTestActivitySession` mutation requires an argument of type `CreateTestActivitySessionVariables`:
const createTestActivitySessionVars: CreateTestActivitySessionVariables = {
  sessionId: ..., 
  testRunId: ..., 
  actorUid: ..., 
  activityId: ..., 
  phaseNumber: ..., 
  variantId: ..., // optional
  contentVersion: ..., 
  publicPayload: ..., 
  answerKey: ..., 
  expiresAt: ..., 
};

// Call the `createTestActivitySessionRef()` function to get a reference to the mutation.
const ref = createTestActivitySessionRef(createTestActivitySessionVars);
// Variables can be defined inline as well.
const ref = createTestActivitySessionRef({ sessionId: ..., testRunId: ..., actorUid: ..., activityId: ..., phaseNumber: ..., variantId: ..., contentVersion: ..., publicPayload: ..., answerKey: ..., expiresAt: ..., });

// You can also pass in a `DataConnect` instance to the `MutationRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = createTestActivitySessionRef(dataConnect, createTestActivitySessionVars);

// Call `executeMutation()` on the reference to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeMutation(ref);

console.log(data.affectedRows);

// Or, you can use the `Promise` API.
executeMutation(ref).then((response) => {
  const data = response.data;
  console.log(data.affectedRows);
});
```

## RecordTestActivityAttempt
You can execute the `RecordTestActivityAttempt` mutation using the following action shortcut function, or by calling `executeMutation()` after calling the following `MutationRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
recordTestActivityAttempt(vars: RecordTestActivityAttemptVariables): MutationPromise<RecordTestActivityAttemptData, RecordTestActivityAttemptVariables>;

interface RecordTestActivityAttemptRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (vars: RecordTestActivityAttemptVariables): MutationRef<RecordTestActivityAttemptData, RecordTestActivityAttemptVariables>;
}
export const recordTestActivityAttemptRef: RecordTestActivityAttemptRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `MutationRef` function.
```typescript
recordTestActivityAttempt(dc: DataConnect, vars: RecordTestActivityAttemptVariables): MutationPromise<RecordTestActivityAttemptData, RecordTestActivityAttemptVariables>;

interface RecordTestActivityAttemptRef {
  ...
  (dc: DataConnect, vars: RecordTestActivityAttemptVariables): MutationRef<RecordTestActivityAttemptData, RecordTestActivityAttemptVariables>;
}
export const recordTestActivityAttemptRef: RecordTestActivityAttemptRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the recordTestActivityAttemptRef:
```typescript
const name = recordTestActivityAttemptRef.operationName;
console.log(name);
```

### Variables
The `RecordTestActivityAttempt` mutation requires an argument of type `RecordTestActivityAttemptVariables`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:

```typescript
export interface RecordTestActivityAttemptVariables {
  attemptId: UUIDString;
  sessionId: UUIDString;
  testRunId: UUIDString;
  actorUid: string;
  activityId: string;
  phaseNumber: number;
  score: number;
  correctAnswers: number;
  wrongAnswers: number;
  passed: boolean;
}
```
### Return Type
Recall that executing the `RecordTestActivityAttempt` mutation returns a `MutationPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `RecordTestActivityAttemptData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface RecordTestActivityAttemptData {
  affectedRows?: number | null;
}
```
### Using `RecordTestActivityAttempt`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, recordTestActivityAttempt, RecordTestActivityAttemptVariables } from '@money-rank/dataconnect';

// The `RecordTestActivityAttempt` mutation requires an argument of type `RecordTestActivityAttemptVariables`:
const recordTestActivityAttemptVars: RecordTestActivityAttemptVariables = {
  attemptId: ..., 
  sessionId: ..., 
  testRunId: ..., 
  actorUid: ..., 
  activityId: ..., 
  phaseNumber: ..., 
  score: ..., 
  correctAnswers: ..., 
  wrongAnswers: ..., 
  passed: ..., 
};

// Call the `recordTestActivityAttempt()` function to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await recordTestActivityAttempt(recordTestActivityAttemptVars);
// Variables can be defined inline as well.
const { data } = await recordTestActivityAttempt({ attemptId: ..., sessionId: ..., testRunId: ..., actorUid: ..., activityId: ..., phaseNumber: ..., score: ..., correctAnswers: ..., wrongAnswers: ..., passed: ..., });

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await recordTestActivityAttempt(dataConnect, recordTestActivityAttemptVars);

console.log(data.affectedRows);

// Or, you can use the `Promise` API.
recordTestActivityAttempt(recordTestActivityAttemptVars).then((response) => {
  const data = response.data;
  console.log(data.affectedRows);
});
```

### Using `RecordTestActivityAttempt`'s `MutationRef` function

```typescript
import { getDataConnect, executeMutation } from 'firebase/data-connect';
import { connectorConfig, recordTestActivityAttemptRef, RecordTestActivityAttemptVariables } from '@money-rank/dataconnect';

// The `RecordTestActivityAttempt` mutation requires an argument of type `RecordTestActivityAttemptVariables`:
const recordTestActivityAttemptVars: RecordTestActivityAttemptVariables = {
  attemptId: ..., 
  sessionId: ..., 
  testRunId: ..., 
  actorUid: ..., 
  activityId: ..., 
  phaseNumber: ..., 
  score: ..., 
  correctAnswers: ..., 
  wrongAnswers: ..., 
  passed: ..., 
};

// Call the `recordTestActivityAttemptRef()` function to get a reference to the mutation.
const ref = recordTestActivityAttemptRef(recordTestActivityAttemptVars);
// Variables can be defined inline as well.
const ref = recordTestActivityAttemptRef({ attemptId: ..., sessionId: ..., testRunId: ..., actorUid: ..., activityId: ..., phaseNumber: ..., score: ..., correctAnswers: ..., wrongAnswers: ..., passed: ..., });

// You can also pass in a `DataConnect` instance to the `MutationRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = recordTestActivityAttemptRef(dataConnect, recordTestActivityAttemptVars);

// Call `executeMutation()` on the reference to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeMutation(ref);

console.log(data.affectedRows);

// Or, you can use the `Promise` API.
executeMutation(ref).then((response) => {
  const data = response.data;
  console.log(data.affectedRows);
});
```

## UpdateAuthoritativeActivitySessionState
You can execute the `UpdateAuthoritativeActivitySessionState` mutation using the following action shortcut function, or by calling `executeMutation()` after calling the following `MutationRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
updateAuthoritativeActivitySessionState(vars: UpdateAuthoritativeActivitySessionStateVariables): MutationPromise<UpdateAuthoritativeActivitySessionStateData, UpdateAuthoritativeActivitySessionStateVariables>;

interface UpdateAuthoritativeActivitySessionStateRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (vars: UpdateAuthoritativeActivitySessionStateVariables): MutationRef<UpdateAuthoritativeActivitySessionStateData, UpdateAuthoritativeActivitySessionStateVariables>;
}
export const updateAuthoritativeActivitySessionStateRef: UpdateAuthoritativeActivitySessionStateRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `MutationRef` function.
```typescript
updateAuthoritativeActivitySessionState(dc: DataConnect, vars: UpdateAuthoritativeActivitySessionStateVariables): MutationPromise<UpdateAuthoritativeActivitySessionStateData, UpdateAuthoritativeActivitySessionStateVariables>;

interface UpdateAuthoritativeActivitySessionStateRef {
  ...
  (dc: DataConnect, vars: UpdateAuthoritativeActivitySessionStateVariables): MutationRef<UpdateAuthoritativeActivitySessionStateData, UpdateAuthoritativeActivitySessionStateVariables>;
}
export const updateAuthoritativeActivitySessionStateRef: UpdateAuthoritativeActivitySessionStateRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the updateAuthoritativeActivitySessionStateRef:
```typescript
const name = updateAuthoritativeActivitySessionStateRef.operationName;
console.log(name);
```

### Variables
The `UpdateAuthoritativeActivitySessionState` mutation requires an argument of type `UpdateAuthoritativeActivitySessionStateVariables`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:

```typescript
export interface UpdateAuthoritativeActivitySessionStateVariables {
  sessionId: UUIDString;
  studentUid: string;
  answerKey: unknown;
  publicPayload: unknown;
}
```
### Return Type
Recall that executing the `UpdateAuthoritativeActivitySessionState` mutation returns a `MutationPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `UpdateAuthoritativeActivitySessionStateData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface UpdateAuthoritativeActivitySessionStateData {
  affectedRows?: number | null;
}
```
### Using `UpdateAuthoritativeActivitySessionState`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, updateAuthoritativeActivitySessionState, UpdateAuthoritativeActivitySessionStateVariables } from '@money-rank/dataconnect';

// The `UpdateAuthoritativeActivitySessionState` mutation requires an argument of type `UpdateAuthoritativeActivitySessionStateVariables`:
const updateAuthoritativeActivitySessionStateVars: UpdateAuthoritativeActivitySessionStateVariables = {
  sessionId: ..., 
  studentUid: ..., 
  answerKey: ..., 
  publicPayload: ..., 
};

// Call the `updateAuthoritativeActivitySessionState()` function to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await updateAuthoritativeActivitySessionState(updateAuthoritativeActivitySessionStateVars);
// Variables can be defined inline as well.
const { data } = await updateAuthoritativeActivitySessionState({ sessionId: ..., studentUid: ..., answerKey: ..., publicPayload: ..., });

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await updateAuthoritativeActivitySessionState(dataConnect, updateAuthoritativeActivitySessionStateVars);

console.log(data.affectedRows);

// Or, you can use the `Promise` API.
updateAuthoritativeActivitySessionState(updateAuthoritativeActivitySessionStateVars).then((response) => {
  const data = response.data;
  console.log(data.affectedRows);
});
```

### Using `UpdateAuthoritativeActivitySessionState`'s `MutationRef` function

```typescript
import { getDataConnect, executeMutation } from 'firebase/data-connect';
import { connectorConfig, updateAuthoritativeActivitySessionStateRef, UpdateAuthoritativeActivitySessionStateVariables } from '@money-rank/dataconnect';

// The `UpdateAuthoritativeActivitySessionState` mutation requires an argument of type `UpdateAuthoritativeActivitySessionStateVariables`:
const updateAuthoritativeActivitySessionStateVars: UpdateAuthoritativeActivitySessionStateVariables = {
  sessionId: ..., 
  studentUid: ..., 
  answerKey: ..., 
  publicPayload: ..., 
};

// Call the `updateAuthoritativeActivitySessionStateRef()` function to get a reference to the mutation.
const ref = updateAuthoritativeActivitySessionStateRef(updateAuthoritativeActivitySessionStateVars);
// Variables can be defined inline as well.
const ref = updateAuthoritativeActivitySessionStateRef({ sessionId: ..., studentUid: ..., answerKey: ..., publicPayload: ..., });

// You can also pass in a `DataConnect` instance to the `MutationRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = updateAuthoritativeActivitySessionStateRef(dataConnect, updateAuthoritativeActivitySessionStateVars);

// Call `executeMutation()` on the reference to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeMutation(ref);

console.log(data.affectedRows);

// Or, you can use the `Promise` API.
executeMutation(ref).then((response) => {
  const data = response.data;
  console.log(data.affectedRows);
});
```

## ImportPedagogicalBank
You can execute the `ImportPedagogicalBank` mutation using the following action shortcut function, or by calling `executeMutation()` after calling the following `MutationRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
importPedagogicalBank(vars: ImportPedagogicalBankVariables): MutationPromise<ImportPedagogicalBankData, ImportPedagogicalBankVariables>;

interface ImportPedagogicalBankRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (vars: ImportPedagogicalBankVariables): MutationRef<ImportPedagogicalBankData, ImportPedagogicalBankVariables>;
}
export const importPedagogicalBankRef: ImportPedagogicalBankRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `MutationRef` function.
```typescript
importPedagogicalBank(dc: DataConnect, vars: ImportPedagogicalBankVariables): MutationPromise<ImportPedagogicalBankData, ImportPedagogicalBankVariables>;

interface ImportPedagogicalBankRef {
  ...
  (dc: DataConnect, vars: ImportPedagogicalBankVariables): MutationRef<ImportPedagogicalBankData, ImportPedagogicalBankVariables>;
}
export const importPedagogicalBankRef: ImportPedagogicalBankRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the importPedagogicalBankRef:
```typescript
const name = importPedagogicalBankRef.operationName;
console.log(name);
```

### Variables
The `ImportPedagogicalBank` mutation requires an argument of type `ImportPedagogicalBankVariables`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:

```typescript
export interface ImportPedagogicalBankVariables {
  loadHash: string;
  loadVersion: string;
  sourceFile: string;
  itemCount: number;
  items: unknown;
}
```
### Return Type
Recall that executing the `ImportPedagogicalBank` mutation returns a `MutationPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `ImportPedagogicalBankData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface ImportPedagogicalBankData {
  importedRows?: number | null;
}
```
### Using `ImportPedagogicalBank`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, importPedagogicalBank, ImportPedagogicalBankVariables } from '@money-rank/dataconnect';

// The `ImportPedagogicalBank` mutation requires an argument of type `ImportPedagogicalBankVariables`:
const importPedagogicalBankVars: ImportPedagogicalBankVariables = {
  loadHash: ..., 
  loadVersion: ..., 
  sourceFile: ..., 
  itemCount: ..., 
  items: ..., 
};

// Call the `importPedagogicalBank()` function to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await importPedagogicalBank(importPedagogicalBankVars);
// Variables can be defined inline as well.
const { data } = await importPedagogicalBank({ loadHash: ..., loadVersion: ..., sourceFile: ..., itemCount: ..., items: ..., });

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await importPedagogicalBank(dataConnect, importPedagogicalBankVars);

console.log(data.importedRows);

// Or, you can use the `Promise` API.
importPedagogicalBank(importPedagogicalBankVars).then((response) => {
  const data = response.data;
  console.log(data.importedRows);
});
```

### Using `ImportPedagogicalBank`'s `MutationRef` function

```typescript
import { getDataConnect, executeMutation } from 'firebase/data-connect';
import { connectorConfig, importPedagogicalBankRef, ImportPedagogicalBankVariables } from '@money-rank/dataconnect';

// The `ImportPedagogicalBank` mutation requires an argument of type `ImportPedagogicalBankVariables`:
const importPedagogicalBankVars: ImportPedagogicalBankVariables = {
  loadHash: ..., 
  loadVersion: ..., 
  sourceFile: ..., 
  itemCount: ..., 
  items: ..., 
};

// Call the `importPedagogicalBankRef()` function to get a reference to the mutation.
const ref = importPedagogicalBankRef(importPedagogicalBankVars);
// Variables can be defined inline as well.
const ref = importPedagogicalBankRef({ loadHash: ..., loadVersion: ..., sourceFile: ..., itemCount: ..., items: ..., });

// You can also pass in a `DataConnect` instance to the `MutationRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = importPedagogicalBankRef(dataConnect, importPedagogicalBankVars);

// Call `executeMutation()` on the reference to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeMutation(ref);

console.log(data.importedRows);

// Or, you can use the `Promise` API.
executeMutation(ref).then((response) => {
  const data = response.data;
  console.log(data.importedRows);
});
```

## BindPilotClass
You can execute the `BindPilotClass` mutation using the following action shortcut function, or by calling `executeMutation()` after calling the following `MutationRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
bindPilotClass(vars: BindPilotClassVariables): MutationPromise<BindPilotClassData, BindPilotClassVariables>;

interface BindPilotClassRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (vars: BindPilotClassVariables): MutationRef<BindPilotClassData, BindPilotClassVariables>;
}
export const bindPilotClassRef: BindPilotClassRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `MutationRef` function.
```typescript
bindPilotClass(dc: DataConnect, vars: BindPilotClassVariables): MutationPromise<BindPilotClassData, BindPilotClassVariables>;

interface BindPilotClassRef {
  ...
  (dc: DataConnect, vars: BindPilotClassVariables): MutationRef<BindPilotClassData, BindPilotClassVariables>;
}
export const bindPilotClassRef: BindPilotClassRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the bindPilotClassRef:
```typescript
const name = bindPilotClassRef.operationName;
console.log(name);
```

### Variables
The `BindPilotClass` mutation requires an argument of type `BindPilotClassVariables`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:

```typescript
export interface BindPilotClassVariables {
  studentUid: string;
  classGroup: StudentClass;
}
```
### Return Type
Recall that executing the `BindPilotClass` mutation returns a `MutationPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `BindPilotClassData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface BindPilotClassData {
  affectedRows?: number | null;
}
```
### Using `BindPilotClass`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, bindPilotClass, BindPilotClassVariables } from '@money-rank/dataconnect';

// The `BindPilotClass` mutation requires an argument of type `BindPilotClassVariables`:
const bindPilotClassVars: BindPilotClassVariables = {
  studentUid: ..., 
  classGroup: ..., 
};

// Call the `bindPilotClass()` function to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await bindPilotClass(bindPilotClassVars);
// Variables can be defined inline as well.
const { data } = await bindPilotClass({ studentUid: ..., classGroup: ..., });

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await bindPilotClass(dataConnect, bindPilotClassVars);

console.log(data.affectedRows);

// Or, you can use the `Promise` API.
bindPilotClass(bindPilotClassVars).then((response) => {
  const data = response.data;
  console.log(data.affectedRows);
});
```

### Using `BindPilotClass`'s `MutationRef` function

```typescript
import { getDataConnect, executeMutation } from 'firebase/data-connect';
import { connectorConfig, bindPilotClassRef, BindPilotClassVariables } from '@money-rank/dataconnect';

// The `BindPilotClass` mutation requires an argument of type `BindPilotClassVariables`:
const bindPilotClassVars: BindPilotClassVariables = {
  studentUid: ..., 
  classGroup: ..., 
};

// Call the `bindPilotClassRef()` function to get a reference to the mutation.
const ref = bindPilotClassRef(bindPilotClassVars);
// Variables can be defined inline as well.
const ref = bindPilotClassRef({ studentUid: ..., classGroup: ..., });

// You can also pass in a `DataConnect` instance to the `MutationRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = bindPilotClassRef(dataConnect, bindPilotClassVars);

// Call `executeMutation()` on the reference to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeMutation(ref);

console.log(data.affectedRows);

// Or, you can use the `Promise` API.
executeMutation(ref).then((response) => {
  const data = response.data;
  console.log(data.affectedRows);
});
```

## UpsertPilotCompetitionPeriod
You can execute the `UpsertPilotCompetitionPeriod` mutation using the following action shortcut function, or by calling `executeMutation()` after calling the following `MutationRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
upsertPilotCompetitionPeriod(vars: UpsertPilotCompetitionPeriodVariables): MutationPromise<UpsertPilotCompetitionPeriodData, UpsertPilotCompetitionPeriodVariables>;

interface UpsertPilotCompetitionPeriodRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (vars: UpsertPilotCompetitionPeriodVariables): MutationRef<UpsertPilotCompetitionPeriodData, UpsertPilotCompetitionPeriodVariables>;
}
export const upsertPilotCompetitionPeriodRef: UpsertPilotCompetitionPeriodRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `MutationRef` function.
```typescript
upsertPilotCompetitionPeriod(dc: DataConnect, vars: UpsertPilotCompetitionPeriodVariables): MutationPromise<UpsertPilotCompetitionPeriodData, UpsertPilotCompetitionPeriodVariables>;

interface UpsertPilotCompetitionPeriodRef {
  ...
  (dc: DataConnect, vars: UpsertPilotCompetitionPeriodVariables): MutationRef<UpsertPilotCompetitionPeriodData, UpsertPilotCompetitionPeriodVariables>;
}
export const upsertPilotCompetitionPeriodRef: UpsertPilotCompetitionPeriodRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the upsertPilotCompetitionPeriodRef:
```typescript
const name = upsertPilotCompetitionPeriodRef.operationName;
console.log(name);
```

### Variables
The `UpsertPilotCompetitionPeriod` mutation requires an argument of type `UpsertPilotCompetitionPeriodVariables`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:

```typescript
export interface UpsertPilotCompetitionPeriodVariables {
  periodId: UUIDString;
  periodKey: string;
  name: string;
  startsAt: TimestampString;
  endsAt: TimestampString;
  schedule: unknown;
}
```
### Return Type
Recall that executing the `UpsertPilotCompetitionPeriod` mutation returns a `MutationPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `UpsertPilotCompetitionPeriodData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface UpsertPilotCompetitionPeriodData {
  affectedRows?: number | null;
}
```
### Using `UpsertPilotCompetitionPeriod`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, upsertPilotCompetitionPeriod, UpsertPilotCompetitionPeriodVariables } from '@money-rank/dataconnect';

// The `UpsertPilotCompetitionPeriod` mutation requires an argument of type `UpsertPilotCompetitionPeriodVariables`:
const upsertPilotCompetitionPeriodVars: UpsertPilotCompetitionPeriodVariables = {
  periodId: ..., 
  periodKey: ..., 
  name: ..., 
  startsAt: ..., 
  endsAt: ..., 
  schedule: ..., 
};

// Call the `upsertPilotCompetitionPeriod()` function to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await upsertPilotCompetitionPeriod(upsertPilotCompetitionPeriodVars);
// Variables can be defined inline as well.
const { data } = await upsertPilotCompetitionPeriod({ periodId: ..., periodKey: ..., name: ..., startsAt: ..., endsAt: ..., schedule: ..., });

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await upsertPilotCompetitionPeriod(dataConnect, upsertPilotCompetitionPeriodVars);

console.log(data.affectedRows);

// Or, you can use the `Promise` API.
upsertPilotCompetitionPeriod(upsertPilotCompetitionPeriodVars).then((response) => {
  const data = response.data;
  console.log(data.affectedRows);
});
```

### Using `UpsertPilotCompetitionPeriod`'s `MutationRef` function

```typescript
import { getDataConnect, executeMutation } from 'firebase/data-connect';
import { connectorConfig, upsertPilotCompetitionPeriodRef, UpsertPilotCompetitionPeriodVariables } from '@money-rank/dataconnect';

// The `UpsertPilotCompetitionPeriod` mutation requires an argument of type `UpsertPilotCompetitionPeriodVariables`:
const upsertPilotCompetitionPeriodVars: UpsertPilotCompetitionPeriodVariables = {
  periodId: ..., 
  periodKey: ..., 
  name: ..., 
  startsAt: ..., 
  endsAt: ..., 
  schedule: ..., 
};

// Call the `upsertPilotCompetitionPeriodRef()` function to get a reference to the mutation.
const ref = upsertPilotCompetitionPeriodRef(upsertPilotCompetitionPeriodVars);
// Variables can be defined inline as well.
const ref = upsertPilotCompetitionPeriodRef({ periodId: ..., periodKey: ..., name: ..., startsAt: ..., endsAt: ..., schedule: ..., });

// You can also pass in a `DataConnect` instance to the `MutationRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = upsertPilotCompetitionPeriodRef(dataConnect, upsertPilotCompetitionPeriodVars);

// Call `executeMutation()` on the reference to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeMutation(ref);

console.log(data.affectedRows);

// Or, you can use the `Promise` API.
executeMutation(ref).then((response) => {
  const data = response.data;
  console.log(data.affectedRows);
});
```

## SeedLoadTestStudents
You can execute the `SeedLoadTestStudents` mutation using the following action shortcut function, or by calling `executeMutation()` after calling the following `MutationRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
seedLoadTestStudents(vars: SeedLoadTestStudentsVariables): MutationPromise<SeedLoadTestStudentsData, SeedLoadTestStudentsVariables>;

interface SeedLoadTestStudentsRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (vars: SeedLoadTestStudentsVariables): MutationRef<SeedLoadTestStudentsData, SeedLoadTestStudentsVariables>;
}
export const seedLoadTestStudentsRef: SeedLoadTestStudentsRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `MutationRef` function.
```typescript
seedLoadTestStudents(dc: DataConnect, vars: SeedLoadTestStudentsVariables): MutationPromise<SeedLoadTestStudentsData, SeedLoadTestStudentsVariables>;

interface SeedLoadTestStudentsRef {
  ...
  (dc: DataConnect, vars: SeedLoadTestStudentsVariables): MutationRef<SeedLoadTestStudentsData, SeedLoadTestStudentsVariables>;
}
export const seedLoadTestStudentsRef: SeedLoadTestStudentsRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the seedLoadTestStudentsRef:
```typescript
const name = seedLoadTestStudentsRef.operationName;
console.log(name);
```

### Variables
The `SeedLoadTestStudents` mutation requires an argument of type `SeedLoadTestStudentsVariables`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:

```typescript
export interface SeedLoadTestStudentsVariables {
  runId: string;
  requestedUsers: number;
  users: unknown;
}
```
### Return Type
Recall that executing the `SeedLoadTestStudents` mutation returns a `MutationPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `SeedLoadTestStudentsData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface SeedLoadTestStudentsData {
  affectedRows?: number | null;
}
```
### Using `SeedLoadTestStudents`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, seedLoadTestStudents, SeedLoadTestStudentsVariables } from '@money-rank/dataconnect';

// The `SeedLoadTestStudents` mutation requires an argument of type `SeedLoadTestStudentsVariables`:
const seedLoadTestStudentsVars: SeedLoadTestStudentsVariables = {
  runId: ..., 
  requestedUsers: ..., 
  users: ..., 
};

// Call the `seedLoadTestStudents()` function to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await seedLoadTestStudents(seedLoadTestStudentsVars);
// Variables can be defined inline as well.
const { data } = await seedLoadTestStudents({ runId: ..., requestedUsers: ..., users: ..., });

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await seedLoadTestStudents(dataConnect, seedLoadTestStudentsVars);

console.log(data.affectedRows);

// Or, you can use the `Promise` API.
seedLoadTestStudents(seedLoadTestStudentsVars).then((response) => {
  const data = response.data;
  console.log(data.affectedRows);
});
```

### Using `SeedLoadTestStudents`'s `MutationRef` function

```typescript
import { getDataConnect, executeMutation } from 'firebase/data-connect';
import { connectorConfig, seedLoadTestStudentsRef, SeedLoadTestStudentsVariables } from '@money-rank/dataconnect';

// The `SeedLoadTestStudents` mutation requires an argument of type `SeedLoadTestStudentsVariables`:
const seedLoadTestStudentsVars: SeedLoadTestStudentsVariables = {
  runId: ..., 
  requestedUsers: ..., 
  users: ..., 
};

// Call the `seedLoadTestStudentsRef()` function to get a reference to the mutation.
const ref = seedLoadTestStudentsRef(seedLoadTestStudentsVars);
// Variables can be defined inline as well.
const ref = seedLoadTestStudentsRef({ runId: ..., requestedUsers: ..., users: ..., });

// You can also pass in a `DataConnect` instance to the `MutationRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = seedLoadTestStudentsRef(dataConnect, seedLoadTestStudentsVars);

// Call `executeMutation()` on the reference to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeMutation(ref);

console.log(data.affectedRows);

// Or, you can use the `Promise` API.
executeMutation(ref).then((response) => {
  const data = response.data;
  console.log(data.affectedRows);
});
```

## RecordLoadTestMetrics
You can execute the `RecordLoadTestMetrics` mutation using the following action shortcut function, or by calling `executeMutation()` after calling the following `MutationRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
recordLoadTestMetrics(vars: RecordLoadTestMetricsVariables): MutationPromise<RecordLoadTestMetricsData, RecordLoadTestMetricsVariables>;

interface RecordLoadTestMetricsRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (vars: RecordLoadTestMetricsVariables): MutationRef<RecordLoadTestMetricsData, RecordLoadTestMetricsVariables>;
}
export const recordLoadTestMetricsRef: RecordLoadTestMetricsRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `MutationRef` function.
```typescript
recordLoadTestMetrics(dc: DataConnect, vars: RecordLoadTestMetricsVariables): MutationPromise<RecordLoadTestMetricsData, RecordLoadTestMetricsVariables>;

interface RecordLoadTestMetricsRef {
  ...
  (dc: DataConnect, vars: RecordLoadTestMetricsVariables): MutationRef<RecordLoadTestMetricsData, RecordLoadTestMetricsVariables>;
}
export const recordLoadTestMetricsRef: RecordLoadTestMetricsRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the recordLoadTestMetricsRef:
```typescript
const name = recordLoadTestMetricsRef.operationName;
console.log(name);
```

### Variables
The `RecordLoadTestMetrics` mutation requires an argument of type `RecordLoadTestMetricsVariables`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:

```typescript
export interface RecordLoadTestMetricsVariables {
  runId: string;
  status: string;
  metrics: unknown;
}
```
### Return Type
Recall that executing the `RecordLoadTestMetrics` mutation returns a `MutationPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `RecordLoadTestMetricsData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface RecordLoadTestMetricsData {
  affectedRows?: number | null;
}
```
### Using `RecordLoadTestMetrics`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, recordLoadTestMetrics, RecordLoadTestMetricsVariables } from '@money-rank/dataconnect';

// The `RecordLoadTestMetrics` mutation requires an argument of type `RecordLoadTestMetricsVariables`:
const recordLoadTestMetricsVars: RecordLoadTestMetricsVariables = {
  runId: ..., 
  status: ..., 
  metrics: ..., 
};

// Call the `recordLoadTestMetrics()` function to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await recordLoadTestMetrics(recordLoadTestMetricsVars);
// Variables can be defined inline as well.
const { data } = await recordLoadTestMetrics({ runId: ..., status: ..., metrics: ..., });

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await recordLoadTestMetrics(dataConnect, recordLoadTestMetricsVars);

console.log(data.affectedRows);

// Or, you can use the `Promise` API.
recordLoadTestMetrics(recordLoadTestMetricsVars).then((response) => {
  const data = response.data;
  console.log(data.affectedRows);
});
```

### Using `RecordLoadTestMetrics`'s `MutationRef` function

```typescript
import { getDataConnect, executeMutation } from 'firebase/data-connect';
import { connectorConfig, recordLoadTestMetricsRef, RecordLoadTestMetricsVariables } from '@money-rank/dataconnect';

// The `RecordLoadTestMetrics` mutation requires an argument of type `RecordLoadTestMetricsVariables`:
const recordLoadTestMetricsVars: RecordLoadTestMetricsVariables = {
  runId: ..., 
  status: ..., 
  metrics: ..., 
};

// Call the `recordLoadTestMetricsRef()` function to get a reference to the mutation.
const ref = recordLoadTestMetricsRef(recordLoadTestMetricsVars);
// Variables can be defined inline as well.
const ref = recordLoadTestMetricsRef({ runId: ..., status: ..., metrics: ..., });

// You can also pass in a `DataConnect` instance to the `MutationRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = recordLoadTestMetricsRef(dataConnect, recordLoadTestMetricsVars);

// Call `executeMutation()` on the reference to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeMutation(ref);

console.log(data.affectedRows);

// Or, you can use the `Promise` API.
executeMutation(ref).then((response) => {
  const data = response.data;
  console.log(data.affectedRows);
});
```

## CleanupMarkedLoadTestStudents
You can execute the `CleanupMarkedLoadTestStudents` mutation using the following action shortcut function, or by calling `executeMutation()` after calling the following `MutationRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
cleanupMarkedLoadTestStudents(vars: CleanupMarkedLoadTestStudentsVariables): MutationPromise<CleanupMarkedLoadTestStudentsData, CleanupMarkedLoadTestStudentsVariables>;

interface CleanupMarkedLoadTestStudentsRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (vars: CleanupMarkedLoadTestStudentsVariables): MutationRef<CleanupMarkedLoadTestStudentsData, CleanupMarkedLoadTestStudentsVariables>;
}
export const cleanupMarkedLoadTestStudentsRef: CleanupMarkedLoadTestStudentsRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `MutationRef` function.
```typescript
cleanupMarkedLoadTestStudents(dc: DataConnect, vars: CleanupMarkedLoadTestStudentsVariables): MutationPromise<CleanupMarkedLoadTestStudentsData, CleanupMarkedLoadTestStudentsVariables>;

interface CleanupMarkedLoadTestStudentsRef {
  ...
  (dc: DataConnect, vars: CleanupMarkedLoadTestStudentsVariables): MutationRef<CleanupMarkedLoadTestStudentsData, CleanupMarkedLoadTestStudentsVariables>;
}
export const cleanupMarkedLoadTestStudentsRef: CleanupMarkedLoadTestStudentsRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the cleanupMarkedLoadTestStudentsRef:
```typescript
const name = cleanupMarkedLoadTestStudentsRef.operationName;
console.log(name);
```

### Variables
The `CleanupMarkedLoadTestStudents` mutation requires an argument of type `CleanupMarkedLoadTestStudentsVariables`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:

```typescript
export interface CleanupMarkedLoadTestStudentsVariables {
  runId: string;
}
```
### Return Type
Recall that executing the `CleanupMarkedLoadTestStudents` mutation returns a `MutationPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `CleanupMarkedLoadTestStudentsData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface CleanupMarkedLoadTestStudentsData {
  affectedRows?: number | null;
}
```
### Using `CleanupMarkedLoadTestStudents`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, cleanupMarkedLoadTestStudents, CleanupMarkedLoadTestStudentsVariables } from '@money-rank/dataconnect';

// The `CleanupMarkedLoadTestStudents` mutation requires an argument of type `CleanupMarkedLoadTestStudentsVariables`:
const cleanupMarkedLoadTestStudentsVars: CleanupMarkedLoadTestStudentsVariables = {
  runId: ..., 
};

// Call the `cleanupMarkedLoadTestStudents()` function to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await cleanupMarkedLoadTestStudents(cleanupMarkedLoadTestStudentsVars);
// Variables can be defined inline as well.
const { data } = await cleanupMarkedLoadTestStudents({ runId: ..., });

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await cleanupMarkedLoadTestStudents(dataConnect, cleanupMarkedLoadTestStudentsVars);

console.log(data.affectedRows);

// Or, you can use the `Promise` API.
cleanupMarkedLoadTestStudents(cleanupMarkedLoadTestStudentsVars).then((response) => {
  const data = response.data;
  console.log(data.affectedRows);
});
```

### Using `CleanupMarkedLoadTestStudents`'s `MutationRef` function

```typescript
import { getDataConnect, executeMutation } from 'firebase/data-connect';
import { connectorConfig, cleanupMarkedLoadTestStudentsRef, CleanupMarkedLoadTestStudentsVariables } from '@money-rank/dataconnect';

// The `CleanupMarkedLoadTestStudents` mutation requires an argument of type `CleanupMarkedLoadTestStudentsVariables`:
const cleanupMarkedLoadTestStudentsVars: CleanupMarkedLoadTestStudentsVariables = {
  runId: ..., 
};

// Call the `cleanupMarkedLoadTestStudentsRef()` function to get a reference to the mutation.
const ref = cleanupMarkedLoadTestStudentsRef(cleanupMarkedLoadTestStudentsVars);
// Variables can be defined inline as well.
const ref = cleanupMarkedLoadTestStudentsRef({ runId: ..., });

// You can also pass in a `DataConnect` instance to the `MutationRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = cleanupMarkedLoadTestStudentsRef(dataConnect, cleanupMarkedLoadTestStudentsVars);

// Call `executeMutation()` on the reference to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeMutation(ref);

console.log(data.affectedRows);

// Or, you can use the `Promise` API.
executeMutation(ref).then((response) => {
  const data = response.data;
  console.log(data.affectedRows);
});
```

## FinalizeLoadTestCleanup
You can execute the `FinalizeLoadTestCleanup` mutation using the following action shortcut function, or by calling `executeMutation()` after calling the following `MutationRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
finalizeLoadTestCleanup(vars: FinalizeLoadTestCleanupVariables): MutationPromise<FinalizeLoadTestCleanupData, FinalizeLoadTestCleanupVariables>;

interface FinalizeLoadTestCleanupRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (vars: FinalizeLoadTestCleanupVariables): MutationRef<FinalizeLoadTestCleanupData, FinalizeLoadTestCleanupVariables>;
}
export const finalizeLoadTestCleanupRef: FinalizeLoadTestCleanupRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `MutationRef` function.
```typescript
finalizeLoadTestCleanup(dc: DataConnect, vars: FinalizeLoadTestCleanupVariables): MutationPromise<FinalizeLoadTestCleanupData, FinalizeLoadTestCleanupVariables>;

interface FinalizeLoadTestCleanupRef {
  ...
  (dc: DataConnect, vars: FinalizeLoadTestCleanupVariables): MutationRef<FinalizeLoadTestCleanupData, FinalizeLoadTestCleanupVariables>;
}
export const finalizeLoadTestCleanupRef: FinalizeLoadTestCleanupRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the finalizeLoadTestCleanupRef:
```typescript
const name = finalizeLoadTestCleanupRef.operationName;
console.log(name);
```

### Variables
The `FinalizeLoadTestCleanup` mutation requires an argument of type `FinalizeLoadTestCleanupVariables`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:

```typescript
export interface FinalizeLoadTestCleanupVariables {
  runId: string;
  deletedAuthUsers: number;
}
```
### Return Type
Recall that executing the `FinalizeLoadTestCleanup` mutation returns a `MutationPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `FinalizeLoadTestCleanupData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface FinalizeLoadTestCleanupData {
  affectedRows?: number | null;
}
```
### Using `FinalizeLoadTestCleanup`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, finalizeLoadTestCleanup, FinalizeLoadTestCleanupVariables } from '@money-rank/dataconnect';

// The `FinalizeLoadTestCleanup` mutation requires an argument of type `FinalizeLoadTestCleanupVariables`:
const finalizeLoadTestCleanupVars: FinalizeLoadTestCleanupVariables = {
  runId: ..., 
  deletedAuthUsers: ..., 
};

// Call the `finalizeLoadTestCleanup()` function to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await finalizeLoadTestCleanup(finalizeLoadTestCleanupVars);
// Variables can be defined inline as well.
const { data } = await finalizeLoadTestCleanup({ runId: ..., deletedAuthUsers: ..., });

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await finalizeLoadTestCleanup(dataConnect, finalizeLoadTestCleanupVars);

console.log(data.affectedRows);

// Or, you can use the `Promise` API.
finalizeLoadTestCleanup(finalizeLoadTestCleanupVars).then((response) => {
  const data = response.data;
  console.log(data.affectedRows);
});
```

### Using `FinalizeLoadTestCleanup`'s `MutationRef` function

```typescript
import { getDataConnect, executeMutation } from 'firebase/data-connect';
import { connectorConfig, finalizeLoadTestCleanupRef, FinalizeLoadTestCleanupVariables } from '@money-rank/dataconnect';

// The `FinalizeLoadTestCleanup` mutation requires an argument of type `FinalizeLoadTestCleanupVariables`:
const finalizeLoadTestCleanupVars: FinalizeLoadTestCleanupVariables = {
  runId: ..., 
  deletedAuthUsers: ..., 
};

// Call the `finalizeLoadTestCleanupRef()` function to get a reference to the mutation.
const ref = finalizeLoadTestCleanupRef(finalizeLoadTestCleanupVars);
// Variables can be defined inline as well.
const ref = finalizeLoadTestCleanupRef({ runId: ..., deletedAuthUsers: ..., });

// You can also pass in a `DataConnect` instance to the `MutationRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = finalizeLoadTestCleanupRef(dataConnect, finalizeLoadTestCleanupVars);

// Call `executeMutation()` on the reference to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeMutation(ref);

console.log(data.affectedRows);

// Or, you can use the `Promise` API.
executeMutation(ref).then((response) => {
  const data = response.data;
  console.log(data.affectedRows);
});
```

## ResetApplicationForFreshStart
You can execute the `ResetApplicationForFreshStart` mutation using the following action shortcut function, or by calling `executeMutation()` after calling the following `MutationRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
resetApplicationForFreshStart(vars: ResetApplicationForFreshStartVariables): MutationPromise<ResetApplicationForFreshStartData, ResetApplicationForFreshStartVariables>;

interface ResetApplicationForFreshStartRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (vars: ResetApplicationForFreshStartVariables): MutationRef<ResetApplicationForFreshStartData, ResetApplicationForFreshStartVariables>;
}
export const resetApplicationForFreshStartRef: ResetApplicationForFreshStartRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `MutationRef` function.
```typescript
resetApplicationForFreshStart(dc: DataConnect, vars: ResetApplicationForFreshStartVariables): MutationPromise<ResetApplicationForFreshStartData, ResetApplicationForFreshStartVariables>;

interface ResetApplicationForFreshStartRef {
  ...
  (dc: DataConnect, vars: ResetApplicationForFreshStartVariables): MutationRef<ResetApplicationForFreshStartData, ResetApplicationForFreshStartVariables>;
}
export const resetApplicationForFreshStartRef: ResetApplicationForFreshStartRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the resetApplicationForFreshStartRef:
```typescript
const name = resetApplicationForFreshStartRef.operationName;
console.log(name);
```

### Variables
The `ResetApplicationForFreshStart` mutation requires an argument of type `ResetApplicationForFreshStartVariables`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:

```typescript
export interface ResetApplicationForFreshStartVariables {
  preservedTeacherEmail: string;
}
```
### Return Type
Recall that executing the `ResetApplicationForFreshStart` mutation returns a `MutationPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `ResetApplicationForFreshStartData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface ResetApplicationForFreshStartData {
  deletedUsers?: number | null;
}
```
### Using `ResetApplicationForFreshStart`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, resetApplicationForFreshStart, ResetApplicationForFreshStartVariables } from '@money-rank/dataconnect';

// The `ResetApplicationForFreshStart` mutation requires an argument of type `ResetApplicationForFreshStartVariables`:
const resetApplicationForFreshStartVars: ResetApplicationForFreshStartVariables = {
  preservedTeacherEmail: ..., 
};

// Call the `resetApplicationForFreshStart()` function to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await resetApplicationForFreshStart(resetApplicationForFreshStartVars);
// Variables can be defined inline as well.
const { data } = await resetApplicationForFreshStart({ preservedTeacherEmail: ..., });

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await resetApplicationForFreshStart(dataConnect, resetApplicationForFreshStartVars);

console.log(data.deletedUsers);

// Or, you can use the `Promise` API.
resetApplicationForFreshStart(resetApplicationForFreshStartVars).then((response) => {
  const data = response.data;
  console.log(data.deletedUsers);
});
```

### Using `ResetApplicationForFreshStart`'s `MutationRef` function

```typescript
import { getDataConnect, executeMutation } from 'firebase/data-connect';
import { connectorConfig, resetApplicationForFreshStartRef, ResetApplicationForFreshStartVariables } from '@money-rank/dataconnect';

// The `ResetApplicationForFreshStart` mutation requires an argument of type `ResetApplicationForFreshStartVariables`:
const resetApplicationForFreshStartVars: ResetApplicationForFreshStartVariables = {
  preservedTeacherEmail: ..., 
};

// Call the `resetApplicationForFreshStartRef()` function to get a reference to the mutation.
const ref = resetApplicationForFreshStartRef(resetApplicationForFreshStartVars);
// Variables can be defined inline as well.
const ref = resetApplicationForFreshStartRef({ preservedTeacherEmail: ..., });

// You can also pass in a `DataConnect` instance to the `MutationRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = resetApplicationForFreshStartRef(dataConnect, resetApplicationForFreshStartVars);

// Call `executeMutation()` on the reference to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeMutation(ref);

console.log(data.deletedUsers);

// Or, you can use the `Promise` API.
executeMutation(ref).then((response) => {
  const data = response.data;
  console.log(data.deletedUsers);
});
```

## CreateWorkshopEvent
You can execute the `CreateWorkshopEvent` mutation using the following action shortcut function, or by calling `executeMutation()` after calling the following `MutationRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
createWorkshopEvent(vars: CreateWorkshopEventVariables): MutationPromise<CreateWorkshopEventData, CreateWorkshopEventVariables>;

interface CreateWorkshopEventRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (vars: CreateWorkshopEventVariables): MutationRef<CreateWorkshopEventData, CreateWorkshopEventVariables>;
}
export const createWorkshopEventRef: CreateWorkshopEventRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `MutationRef` function.
```typescript
createWorkshopEvent(dc: DataConnect, vars: CreateWorkshopEventVariables): MutationPromise<CreateWorkshopEventData, CreateWorkshopEventVariables>;

interface CreateWorkshopEventRef {
  ...
  (dc: DataConnect, vars: CreateWorkshopEventVariables): MutationRef<CreateWorkshopEventData, CreateWorkshopEventVariables>;
}
export const createWorkshopEventRef: CreateWorkshopEventRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the createWorkshopEventRef:
```typescript
const name = createWorkshopEventRef.operationName;
console.log(name);
```

### Variables
The `CreateWorkshopEvent` mutation requires an argument of type `CreateWorkshopEventVariables`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:

```typescript
export interface CreateWorkshopEventVariables {
  eventId: UUIDString;
  actorUid: string;
  competitionPeriodId: UUIDString;
  name: string;
  trailKey: string;
}
```
### Return Type
Recall that executing the `CreateWorkshopEvent` mutation returns a `MutationPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `CreateWorkshopEventData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface CreateWorkshopEventData {
  affectedRows?: number | null;
}
```
### Using `CreateWorkshopEvent`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, createWorkshopEvent, CreateWorkshopEventVariables } from '@money-rank/dataconnect';

// The `CreateWorkshopEvent` mutation requires an argument of type `CreateWorkshopEventVariables`:
const createWorkshopEventVars: CreateWorkshopEventVariables = {
  eventId: ..., 
  actorUid: ..., 
  competitionPeriodId: ..., 
  name: ..., 
  trailKey: ..., 
};

// Call the `createWorkshopEvent()` function to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await createWorkshopEvent(createWorkshopEventVars);
// Variables can be defined inline as well.
const { data } = await createWorkshopEvent({ eventId: ..., actorUid: ..., competitionPeriodId: ..., name: ..., trailKey: ..., });

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await createWorkshopEvent(dataConnect, createWorkshopEventVars);

console.log(data.affectedRows);

// Or, you can use the `Promise` API.
createWorkshopEvent(createWorkshopEventVars).then((response) => {
  const data = response.data;
  console.log(data.affectedRows);
});
```

### Using `CreateWorkshopEvent`'s `MutationRef` function

```typescript
import { getDataConnect, executeMutation } from 'firebase/data-connect';
import { connectorConfig, createWorkshopEventRef, CreateWorkshopEventVariables } from '@money-rank/dataconnect';

// The `CreateWorkshopEvent` mutation requires an argument of type `CreateWorkshopEventVariables`:
const createWorkshopEventVars: CreateWorkshopEventVariables = {
  eventId: ..., 
  actorUid: ..., 
  competitionPeriodId: ..., 
  name: ..., 
  trailKey: ..., 
};

// Call the `createWorkshopEventRef()` function to get a reference to the mutation.
const ref = createWorkshopEventRef(createWorkshopEventVars);
// Variables can be defined inline as well.
const ref = createWorkshopEventRef({ eventId: ..., actorUid: ..., competitionPeriodId: ..., name: ..., trailKey: ..., });

// You can also pass in a `DataConnect` instance to the `MutationRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = createWorkshopEventRef(dataConnect, createWorkshopEventVars);

// Call `executeMutation()` on the reference to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeMutation(ref);

console.log(data.affectedRows);

// Or, you can use the `Promise` API.
executeMutation(ref).then((response) => {
  const data = response.data;
  console.log(data.affectedRows);
});
```

## CreateWorkshopTeam
You can execute the `CreateWorkshopTeam` mutation using the following action shortcut function, or by calling `executeMutation()` after calling the following `MutationRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
createWorkshopTeam(vars: CreateWorkshopTeamVariables): MutationPromise<CreateWorkshopTeamData, CreateWorkshopTeamVariables>;

interface CreateWorkshopTeamRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (vars: CreateWorkshopTeamVariables): MutationRef<CreateWorkshopTeamData, CreateWorkshopTeamVariables>;
}
export const createWorkshopTeamRef: CreateWorkshopTeamRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `MutationRef` function.
```typescript
createWorkshopTeam(dc: DataConnect, vars: CreateWorkshopTeamVariables): MutationPromise<CreateWorkshopTeamData, CreateWorkshopTeamVariables>;

interface CreateWorkshopTeamRef {
  ...
  (dc: DataConnect, vars: CreateWorkshopTeamVariables): MutationRef<CreateWorkshopTeamData, CreateWorkshopTeamVariables>;
}
export const createWorkshopTeamRef: CreateWorkshopTeamRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the createWorkshopTeamRef:
```typescript
const name = createWorkshopTeamRef.operationName;
console.log(name);
```

### Variables
The `CreateWorkshopTeam` mutation requires an argument of type `CreateWorkshopTeamVariables`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:

```typescript
export interface CreateWorkshopTeamVariables {
  teamId: UUIDString;
  actorUid: string;
  eventId: UUIDString;
  name: string;
  joinCode: string;
}
```
### Return Type
Recall that executing the `CreateWorkshopTeam` mutation returns a `MutationPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `CreateWorkshopTeamData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface CreateWorkshopTeamData {
  affectedRows?: number | null;
}
```
### Using `CreateWorkshopTeam`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, createWorkshopTeam, CreateWorkshopTeamVariables } from '@money-rank/dataconnect';

// The `CreateWorkshopTeam` mutation requires an argument of type `CreateWorkshopTeamVariables`:
const createWorkshopTeamVars: CreateWorkshopTeamVariables = {
  teamId: ..., 
  actorUid: ..., 
  eventId: ..., 
  name: ..., 
  joinCode: ..., 
};

// Call the `createWorkshopTeam()` function to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await createWorkshopTeam(createWorkshopTeamVars);
// Variables can be defined inline as well.
const { data } = await createWorkshopTeam({ teamId: ..., actorUid: ..., eventId: ..., name: ..., joinCode: ..., });

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await createWorkshopTeam(dataConnect, createWorkshopTeamVars);

console.log(data.affectedRows);

// Or, you can use the `Promise` API.
createWorkshopTeam(createWorkshopTeamVars).then((response) => {
  const data = response.data;
  console.log(data.affectedRows);
});
```

### Using `CreateWorkshopTeam`'s `MutationRef` function

```typescript
import { getDataConnect, executeMutation } from 'firebase/data-connect';
import { connectorConfig, createWorkshopTeamRef, CreateWorkshopTeamVariables } from '@money-rank/dataconnect';

// The `CreateWorkshopTeam` mutation requires an argument of type `CreateWorkshopTeamVariables`:
const createWorkshopTeamVars: CreateWorkshopTeamVariables = {
  teamId: ..., 
  actorUid: ..., 
  eventId: ..., 
  name: ..., 
  joinCode: ..., 
};

// Call the `createWorkshopTeamRef()` function to get a reference to the mutation.
const ref = createWorkshopTeamRef(createWorkshopTeamVars);
// Variables can be defined inline as well.
const ref = createWorkshopTeamRef({ teamId: ..., actorUid: ..., eventId: ..., name: ..., joinCode: ..., });

// You can also pass in a `DataConnect` instance to the `MutationRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = createWorkshopTeamRef(dataConnect, createWorkshopTeamVars);

// Call `executeMutation()` on the reference to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeMutation(ref);

console.log(data.affectedRows);

// Or, you can use the `Promise` API.
executeMutation(ref).then((response) => {
  const data = response.data;
  console.log(data.affectedRows);
});
```

## DeleteEmptyWorkshopTeam
You can execute the `DeleteEmptyWorkshopTeam` mutation using the following action shortcut function, or by calling `executeMutation()` after calling the following `MutationRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
deleteEmptyWorkshopTeam(vars: DeleteEmptyWorkshopTeamVariables): MutationPromise<DeleteEmptyWorkshopTeamData, DeleteEmptyWorkshopTeamVariables>;

interface DeleteEmptyWorkshopTeamRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (vars: DeleteEmptyWorkshopTeamVariables): MutationRef<DeleteEmptyWorkshopTeamData, DeleteEmptyWorkshopTeamVariables>;
}
export const deleteEmptyWorkshopTeamRef: DeleteEmptyWorkshopTeamRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `MutationRef` function.
```typescript
deleteEmptyWorkshopTeam(dc: DataConnect, vars: DeleteEmptyWorkshopTeamVariables): MutationPromise<DeleteEmptyWorkshopTeamData, DeleteEmptyWorkshopTeamVariables>;

interface DeleteEmptyWorkshopTeamRef {
  ...
  (dc: DataConnect, vars: DeleteEmptyWorkshopTeamVariables): MutationRef<DeleteEmptyWorkshopTeamData, DeleteEmptyWorkshopTeamVariables>;
}
export const deleteEmptyWorkshopTeamRef: DeleteEmptyWorkshopTeamRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the deleteEmptyWorkshopTeamRef:
```typescript
const name = deleteEmptyWorkshopTeamRef.operationName;
console.log(name);
```

### Variables
The `DeleteEmptyWorkshopTeam` mutation requires an argument of type `DeleteEmptyWorkshopTeamVariables`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:

```typescript
export interface DeleteEmptyWorkshopTeamVariables {
  actorUid: string;
  eventId: UUIDString;
  teamId: UUIDString;
}
```
### Return Type
Recall that executing the `DeleteEmptyWorkshopTeam` mutation returns a `MutationPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `DeleteEmptyWorkshopTeamData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface DeleteEmptyWorkshopTeamData {
  affectedRows?: number | null;
}
```
### Using `DeleteEmptyWorkshopTeam`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, deleteEmptyWorkshopTeam, DeleteEmptyWorkshopTeamVariables } from '@money-rank/dataconnect';

// The `DeleteEmptyWorkshopTeam` mutation requires an argument of type `DeleteEmptyWorkshopTeamVariables`:
const deleteEmptyWorkshopTeamVars: DeleteEmptyWorkshopTeamVariables = {
  actorUid: ..., 
  eventId: ..., 
  teamId: ..., 
};

// Call the `deleteEmptyWorkshopTeam()` function to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await deleteEmptyWorkshopTeam(deleteEmptyWorkshopTeamVars);
// Variables can be defined inline as well.
const { data } = await deleteEmptyWorkshopTeam({ actorUid: ..., eventId: ..., teamId: ..., });

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await deleteEmptyWorkshopTeam(dataConnect, deleteEmptyWorkshopTeamVars);

console.log(data.affectedRows);

// Or, you can use the `Promise` API.
deleteEmptyWorkshopTeam(deleteEmptyWorkshopTeamVars).then((response) => {
  const data = response.data;
  console.log(data.affectedRows);
});
```

### Using `DeleteEmptyWorkshopTeam`'s `MutationRef` function

```typescript
import { getDataConnect, executeMutation } from 'firebase/data-connect';
import { connectorConfig, deleteEmptyWorkshopTeamRef, DeleteEmptyWorkshopTeamVariables } from '@money-rank/dataconnect';

// The `DeleteEmptyWorkshopTeam` mutation requires an argument of type `DeleteEmptyWorkshopTeamVariables`:
const deleteEmptyWorkshopTeamVars: DeleteEmptyWorkshopTeamVariables = {
  actorUid: ..., 
  eventId: ..., 
  teamId: ..., 
};

// Call the `deleteEmptyWorkshopTeamRef()` function to get a reference to the mutation.
const ref = deleteEmptyWorkshopTeamRef(deleteEmptyWorkshopTeamVars);
// Variables can be defined inline as well.
const ref = deleteEmptyWorkshopTeamRef({ actorUid: ..., eventId: ..., teamId: ..., });

// You can also pass in a `DataConnect` instance to the `MutationRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = deleteEmptyWorkshopTeamRef(dataConnect, deleteEmptyWorkshopTeamVars);

// Call `executeMutation()` on the reference to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeMutation(ref);

console.log(data.affectedRows);

// Or, you can use the `Promise` API.
executeMutation(ref).then((response) => {
  const data = response.data;
  console.log(data.affectedRows);
});
```

## JoinWorkshopTeamAndCompleteProfile
You can execute the `JoinWorkshopTeamAndCompleteProfile` mutation using the following action shortcut function, or by calling `executeMutation()` after calling the following `MutationRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
joinWorkshopTeamAndCompleteProfile(vars: JoinWorkshopTeamAndCompleteProfileVariables): MutationPromise<JoinWorkshopTeamAndCompleteProfileData, JoinWorkshopTeamAndCompleteProfileVariables>;

interface JoinWorkshopTeamAndCompleteProfileRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (vars: JoinWorkshopTeamAndCompleteProfileVariables): MutationRef<JoinWorkshopTeamAndCompleteProfileData, JoinWorkshopTeamAndCompleteProfileVariables>;
}
export const joinWorkshopTeamAndCompleteProfileRef: JoinWorkshopTeamAndCompleteProfileRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `MutationRef` function.
```typescript
joinWorkshopTeamAndCompleteProfile(dc: DataConnect, vars: JoinWorkshopTeamAndCompleteProfileVariables): MutationPromise<JoinWorkshopTeamAndCompleteProfileData, JoinWorkshopTeamAndCompleteProfileVariables>;

interface JoinWorkshopTeamAndCompleteProfileRef {
  ...
  (dc: DataConnect, vars: JoinWorkshopTeamAndCompleteProfileVariables): MutationRef<JoinWorkshopTeamAndCompleteProfileData, JoinWorkshopTeamAndCompleteProfileVariables>;
}
export const joinWorkshopTeamAndCompleteProfileRef: JoinWorkshopTeamAndCompleteProfileRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the joinWorkshopTeamAndCompleteProfileRef:
```typescript
const name = joinWorkshopTeamAndCompleteProfileRef.operationName;
console.log(name);
```

### Variables
The `JoinWorkshopTeamAndCompleteProfile` mutation requires an argument of type `JoinWorkshopTeamAndCompleteProfileVariables`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:

```typescript
export interface JoinWorkshopTeamAndCompleteProfileVariables {
  studentUid: string;
  email: string;
  preferredName: string;
  fullName: string;
  className: string;
  joinCode: string;
  avatarId?: ProfessionalAvatar | null;
  avatarUrl?: string | null;
}
```
### Return Type
Recall that executing the `JoinWorkshopTeamAndCompleteProfile` mutation returns a `MutationPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `JoinWorkshopTeamAndCompleteProfileData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface JoinWorkshopTeamAndCompleteProfileData {
  affectedRows?: number | null;
}
```
### Using `JoinWorkshopTeamAndCompleteProfile`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, joinWorkshopTeamAndCompleteProfile, JoinWorkshopTeamAndCompleteProfileVariables } from '@money-rank/dataconnect';

// The `JoinWorkshopTeamAndCompleteProfile` mutation requires an argument of type `JoinWorkshopTeamAndCompleteProfileVariables`:
const joinWorkshopTeamAndCompleteProfileVars: JoinWorkshopTeamAndCompleteProfileVariables = {
  studentUid: ..., 
  email: ..., 
  preferredName: ..., 
  fullName: ..., 
  className: ..., 
  joinCode: ..., 
  avatarId: ..., // optional
  avatarUrl: ..., // optional
};

// Call the `joinWorkshopTeamAndCompleteProfile()` function to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await joinWorkshopTeamAndCompleteProfile(joinWorkshopTeamAndCompleteProfileVars);
// Variables can be defined inline as well.
const { data } = await joinWorkshopTeamAndCompleteProfile({ studentUid: ..., email: ..., preferredName: ..., fullName: ..., className: ..., joinCode: ..., avatarId: ..., avatarUrl: ..., });

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await joinWorkshopTeamAndCompleteProfile(dataConnect, joinWorkshopTeamAndCompleteProfileVars);

console.log(data.affectedRows);

// Or, you can use the `Promise` API.
joinWorkshopTeamAndCompleteProfile(joinWorkshopTeamAndCompleteProfileVars).then((response) => {
  const data = response.data;
  console.log(data.affectedRows);
});
```

### Using `JoinWorkshopTeamAndCompleteProfile`'s `MutationRef` function

```typescript
import { getDataConnect, executeMutation } from 'firebase/data-connect';
import { connectorConfig, joinWorkshopTeamAndCompleteProfileRef, JoinWorkshopTeamAndCompleteProfileVariables } from '@money-rank/dataconnect';

// The `JoinWorkshopTeamAndCompleteProfile` mutation requires an argument of type `JoinWorkshopTeamAndCompleteProfileVariables`:
const joinWorkshopTeamAndCompleteProfileVars: JoinWorkshopTeamAndCompleteProfileVariables = {
  studentUid: ..., 
  email: ..., 
  preferredName: ..., 
  fullName: ..., 
  className: ..., 
  joinCode: ..., 
  avatarId: ..., // optional
  avatarUrl: ..., // optional
};

// Call the `joinWorkshopTeamAndCompleteProfileRef()` function to get a reference to the mutation.
const ref = joinWorkshopTeamAndCompleteProfileRef(joinWorkshopTeamAndCompleteProfileVars);
// Variables can be defined inline as well.
const ref = joinWorkshopTeamAndCompleteProfileRef({ studentUid: ..., email: ..., preferredName: ..., fullName: ..., className: ..., joinCode: ..., avatarId: ..., avatarUrl: ..., });

// You can also pass in a `DataConnect` instance to the `MutationRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = joinWorkshopTeamAndCompleteProfileRef(dataConnect, joinWorkshopTeamAndCompleteProfileVars);

// Call `executeMutation()` on the reference to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeMutation(ref);

console.log(data.affectedRows);

// Or, you can use the `Promise` API.
executeMutation(ref).then((response) => {
  const data = response.data;
  console.log(data.affectedRows);
});
```

## RecordWorkshopActivityAttempt
You can execute the `RecordWorkshopActivityAttempt` mutation using the following action shortcut function, or by calling `executeMutation()` after calling the following `MutationRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
recordWorkshopActivityAttempt(vars: RecordWorkshopActivityAttemptVariables): MutationPromise<RecordWorkshopActivityAttemptData, RecordWorkshopActivityAttemptVariables>;

interface RecordWorkshopActivityAttemptRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (vars: RecordWorkshopActivityAttemptVariables): MutationRef<RecordWorkshopActivityAttemptData, RecordWorkshopActivityAttemptVariables>;
}
export const recordWorkshopActivityAttemptRef: RecordWorkshopActivityAttemptRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `MutationRef` function.
```typescript
recordWorkshopActivityAttempt(dc: DataConnect, vars: RecordWorkshopActivityAttemptVariables): MutationPromise<RecordWorkshopActivityAttemptData, RecordWorkshopActivityAttemptVariables>;

interface RecordWorkshopActivityAttemptRef {
  ...
  (dc: DataConnect, vars: RecordWorkshopActivityAttemptVariables): MutationRef<RecordWorkshopActivityAttemptData, RecordWorkshopActivityAttemptVariables>;
}
export const recordWorkshopActivityAttemptRef: RecordWorkshopActivityAttemptRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the recordWorkshopActivityAttemptRef:
```typescript
const name = recordWorkshopActivityAttemptRef.operationName;
console.log(name);
```

### Variables
The `RecordWorkshopActivityAttempt` mutation requires an argument of type `RecordWorkshopActivityAttemptVariables`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:

```typescript
export interface RecordWorkshopActivityAttemptVariables {
  attemptId: UUIDString;
  sessionId: UUIDString;
  studentUid: string;
  activityId: string;
  phaseNumber: number;
  score: number;
  correctAnswers: number;
  wrongAnswers: number;
}
```
### Return Type
Recall that executing the `RecordWorkshopActivityAttempt` mutation returns a `MutationPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `RecordWorkshopActivityAttemptData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface RecordWorkshopActivityAttemptData {
  affectedRows?: number | null;
}
```
### Using `RecordWorkshopActivityAttempt`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, recordWorkshopActivityAttempt, RecordWorkshopActivityAttemptVariables } from '@money-rank/dataconnect';

// The `RecordWorkshopActivityAttempt` mutation requires an argument of type `RecordWorkshopActivityAttemptVariables`:
const recordWorkshopActivityAttemptVars: RecordWorkshopActivityAttemptVariables = {
  attemptId: ..., 
  sessionId: ..., 
  studentUid: ..., 
  activityId: ..., 
  phaseNumber: ..., 
  score: ..., 
  correctAnswers: ..., 
  wrongAnswers: ..., 
};

// Call the `recordWorkshopActivityAttempt()` function to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await recordWorkshopActivityAttempt(recordWorkshopActivityAttemptVars);
// Variables can be defined inline as well.
const { data } = await recordWorkshopActivityAttempt({ attemptId: ..., sessionId: ..., studentUid: ..., activityId: ..., phaseNumber: ..., score: ..., correctAnswers: ..., wrongAnswers: ..., });

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await recordWorkshopActivityAttempt(dataConnect, recordWorkshopActivityAttemptVars);

console.log(data.affectedRows);

// Or, you can use the `Promise` API.
recordWorkshopActivityAttempt(recordWorkshopActivityAttemptVars).then((response) => {
  const data = response.data;
  console.log(data.affectedRows);
});
```

### Using `RecordWorkshopActivityAttempt`'s `MutationRef` function

```typescript
import { getDataConnect, executeMutation } from 'firebase/data-connect';
import { connectorConfig, recordWorkshopActivityAttemptRef, RecordWorkshopActivityAttemptVariables } from '@money-rank/dataconnect';

// The `RecordWorkshopActivityAttempt` mutation requires an argument of type `RecordWorkshopActivityAttemptVariables`:
const recordWorkshopActivityAttemptVars: RecordWorkshopActivityAttemptVariables = {
  attemptId: ..., 
  sessionId: ..., 
  studentUid: ..., 
  activityId: ..., 
  phaseNumber: ..., 
  score: ..., 
  correctAnswers: ..., 
  wrongAnswers: ..., 
};

// Call the `recordWorkshopActivityAttemptRef()` function to get a reference to the mutation.
const ref = recordWorkshopActivityAttemptRef(recordWorkshopActivityAttemptVars);
// Variables can be defined inline as well.
const ref = recordWorkshopActivityAttemptRef({ attemptId: ..., sessionId: ..., studentUid: ..., activityId: ..., phaseNumber: ..., score: ..., correctAnswers: ..., wrongAnswers: ..., });

// You can also pass in a `DataConnect` instance to the `MutationRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = recordWorkshopActivityAttemptRef(dataConnect, recordWorkshopActivityAttemptVars);

// Call `executeMutation()` on the reference to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeMutation(ref);

console.log(data.affectedRows);

// Or, you can use the `Promise` API.
executeMutation(ref).then((response) => {
  const data = response.data;
  console.log(data.affectedRows);
});
```

## CreateWorkshopCompetitionPeriod
You can execute the `CreateWorkshopCompetitionPeriod` mutation using the following action shortcut function, or by calling `executeMutation()` after calling the following `MutationRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
createWorkshopCompetitionPeriod(vars: CreateWorkshopCompetitionPeriodVariables): MutationPromise<CreateWorkshopCompetitionPeriodData, CreateWorkshopCompetitionPeriodVariables>;

interface CreateWorkshopCompetitionPeriodRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (vars: CreateWorkshopCompetitionPeriodVariables): MutationRef<CreateWorkshopCompetitionPeriodData, CreateWorkshopCompetitionPeriodVariables>;
}
export const createWorkshopCompetitionPeriodRef: CreateWorkshopCompetitionPeriodRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `MutationRef` function.
```typescript
createWorkshopCompetitionPeriod(dc: DataConnect, vars: CreateWorkshopCompetitionPeriodVariables): MutationPromise<CreateWorkshopCompetitionPeriodData, CreateWorkshopCompetitionPeriodVariables>;

interface CreateWorkshopCompetitionPeriodRef {
  ...
  (dc: DataConnect, vars: CreateWorkshopCompetitionPeriodVariables): MutationRef<CreateWorkshopCompetitionPeriodData, CreateWorkshopCompetitionPeriodVariables>;
}
export const createWorkshopCompetitionPeriodRef: CreateWorkshopCompetitionPeriodRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the createWorkshopCompetitionPeriodRef:
```typescript
const name = createWorkshopCompetitionPeriodRef.operationName;
console.log(name);
```

### Variables
The `CreateWorkshopCompetitionPeriod` mutation requires an argument of type `CreateWorkshopCompetitionPeriodVariables`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:

```typescript
export interface CreateWorkshopCompetitionPeriodVariables {
  periodId: UUIDString;
  name: string;
  startsAt: TimestampString;
  endsAt: TimestampString;
  status: CompetitionPeriodStatus;
  actorUid: string;
}
```
### Return Type
Recall that executing the `CreateWorkshopCompetitionPeriod` mutation returns a `MutationPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `CreateWorkshopCompetitionPeriodData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface CreateWorkshopCompetitionPeriodData {
  createdPeriod?: unknown | null;
}
```
### Using `CreateWorkshopCompetitionPeriod`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, createWorkshopCompetitionPeriod, CreateWorkshopCompetitionPeriodVariables } from '@money-rank/dataconnect';

// The `CreateWorkshopCompetitionPeriod` mutation requires an argument of type `CreateWorkshopCompetitionPeriodVariables`:
const createWorkshopCompetitionPeriodVars: CreateWorkshopCompetitionPeriodVariables = {
  periodId: ..., 
  name: ..., 
  startsAt: ..., 
  endsAt: ..., 
  status: ..., 
  actorUid: ..., 
};

// Call the `createWorkshopCompetitionPeriod()` function to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await createWorkshopCompetitionPeriod(createWorkshopCompetitionPeriodVars);
// Variables can be defined inline as well.
const { data } = await createWorkshopCompetitionPeriod({ periodId: ..., name: ..., startsAt: ..., endsAt: ..., status: ..., actorUid: ..., });

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await createWorkshopCompetitionPeriod(dataConnect, createWorkshopCompetitionPeriodVars);

console.log(data.createdPeriod);

// Or, you can use the `Promise` API.
createWorkshopCompetitionPeriod(createWorkshopCompetitionPeriodVars).then((response) => {
  const data = response.data;
  console.log(data.createdPeriod);
});
```

### Using `CreateWorkshopCompetitionPeriod`'s `MutationRef` function

```typescript
import { getDataConnect, executeMutation } from 'firebase/data-connect';
import { connectorConfig, createWorkshopCompetitionPeriodRef, CreateWorkshopCompetitionPeriodVariables } from '@money-rank/dataconnect';

// The `CreateWorkshopCompetitionPeriod` mutation requires an argument of type `CreateWorkshopCompetitionPeriodVariables`:
const createWorkshopCompetitionPeriodVars: CreateWorkshopCompetitionPeriodVariables = {
  periodId: ..., 
  name: ..., 
  startsAt: ..., 
  endsAt: ..., 
  status: ..., 
  actorUid: ..., 
};

// Call the `createWorkshopCompetitionPeriodRef()` function to get a reference to the mutation.
const ref = createWorkshopCompetitionPeriodRef(createWorkshopCompetitionPeriodVars);
// Variables can be defined inline as well.
const ref = createWorkshopCompetitionPeriodRef({ periodId: ..., name: ..., startsAt: ..., endsAt: ..., status: ..., actorUid: ..., });

// You can also pass in a `DataConnect` instance to the `MutationRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = createWorkshopCompetitionPeriodRef(dataConnect, createWorkshopCompetitionPeriodVars);

// Call `executeMutation()` on the reference to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeMutation(ref);

console.log(data.createdPeriod);

// Or, you can use the `Promise` API.
executeMutation(ref).then((response) => {
  const data = response.data;
  console.log(data.createdPeriod);
});
```

## SetUserAdminFlag
You can execute the `SetUserAdminFlag` mutation using the following action shortcut function, or by calling `executeMutation()` after calling the following `MutationRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
setUserAdminFlag(vars: SetUserAdminFlagVariables): MutationPromise<SetUserAdminFlagData, SetUserAdminFlagVariables>;

interface SetUserAdminFlagRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (vars: SetUserAdminFlagVariables): MutationRef<SetUserAdminFlagData, SetUserAdminFlagVariables>;
}
export const setUserAdminFlagRef: SetUserAdminFlagRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `MutationRef` function.
```typescript
setUserAdminFlag(dc: DataConnect, vars: SetUserAdminFlagVariables): MutationPromise<SetUserAdminFlagData, SetUserAdminFlagVariables>;

interface SetUserAdminFlagRef {
  ...
  (dc: DataConnect, vars: SetUserAdminFlagVariables): MutationRef<SetUserAdminFlagData, SetUserAdminFlagVariables>;
}
export const setUserAdminFlagRef: SetUserAdminFlagRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the setUserAdminFlagRef:
```typescript
const name = setUserAdminFlagRef.operationName;
console.log(name);
```

### Variables
The `SetUserAdminFlag` mutation requires an argument of type `SetUserAdminFlagVariables`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:

```typescript
export interface SetUserAdminFlagVariables {
  uid: string;
  isAdmin: boolean;
}
```
### Return Type
Recall that executing the `SetUserAdminFlag` mutation returns a `MutationPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `SetUserAdminFlagData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface SetUserAdminFlagData {
  affectedRows?: number | null;
}
```
### Using `SetUserAdminFlag`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, setUserAdminFlag, SetUserAdminFlagVariables } from '@money-rank/dataconnect';

// The `SetUserAdminFlag` mutation requires an argument of type `SetUserAdminFlagVariables`:
const setUserAdminFlagVars: SetUserAdminFlagVariables = {
  uid: ..., 
  isAdmin: ..., 
};

// Call the `setUserAdminFlag()` function to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await setUserAdminFlag(setUserAdminFlagVars);
// Variables can be defined inline as well.
const { data } = await setUserAdminFlag({ uid: ..., isAdmin: ..., });

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await setUserAdminFlag(dataConnect, setUserAdminFlagVars);

console.log(data.affectedRows);

// Or, you can use the `Promise` API.
setUserAdminFlag(setUserAdminFlagVars).then((response) => {
  const data = response.data;
  console.log(data.affectedRows);
});
```

### Using `SetUserAdminFlag`'s `MutationRef` function

```typescript
import { getDataConnect, executeMutation } from 'firebase/data-connect';
import { connectorConfig, setUserAdminFlagRef, SetUserAdminFlagVariables } from '@money-rank/dataconnect';

// The `SetUserAdminFlag` mutation requires an argument of type `SetUserAdminFlagVariables`:
const setUserAdminFlagVars: SetUserAdminFlagVariables = {
  uid: ..., 
  isAdmin: ..., 
};

// Call the `setUserAdminFlagRef()` function to get a reference to the mutation.
const ref = setUserAdminFlagRef(setUserAdminFlagVars);
// Variables can be defined inline as well.
const ref = setUserAdminFlagRef({ uid: ..., isAdmin: ..., });

// You can also pass in a `DataConnect` instance to the `MutationRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = setUserAdminFlagRef(dataConnect, setUserAdminFlagVars);

// Call `executeMutation()` on the reference to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeMutation(ref);

console.log(data.affectedRows);

// Or, you can use the `Promise` API.
executeMutation(ref).then((response) => {
  const data = response.data;
  console.log(data.affectedRows);
});
```

## AcceptPendingStaffInvite
You can execute the `AcceptPendingStaffInvite` mutation using the following action shortcut function, or by calling `executeMutation()` after calling the following `MutationRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
acceptPendingStaffInvite(vars: AcceptPendingStaffInviteVariables): MutationPromise<AcceptPendingStaffInviteData, AcceptPendingStaffInviteVariables>;

interface AcceptPendingStaffInviteRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (vars: AcceptPendingStaffInviteVariables): MutationRef<AcceptPendingStaffInviteData, AcceptPendingStaffInviteVariables>;
}
export const acceptPendingStaffInviteRef: AcceptPendingStaffInviteRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `MutationRef` function.
```typescript
acceptPendingStaffInvite(dc: DataConnect, vars: AcceptPendingStaffInviteVariables): MutationPromise<AcceptPendingStaffInviteData, AcceptPendingStaffInviteVariables>;

interface AcceptPendingStaffInviteRef {
  ...
  (dc: DataConnect, vars: AcceptPendingStaffInviteVariables): MutationRef<AcceptPendingStaffInviteData, AcceptPendingStaffInviteVariables>;
}
export const acceptPendingStaffInviteRef: AcceptPendingStaffInviteRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the acceptPendingStaffInviteRef:
```typescript
const name = acceptPendingStaffInviteRef.operationName;
console.log(name);
```

### Variables
The `AcceptPendingStaffInvite` mutation requires an argument of type `AcceptPendingStaffInviteVariables`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:

```typescript
export interface AcceptPendingStaffInviteVariables {
  uid: string;
}
```
### Return Type
Recall that executing the `AcceptPendingStaffInvite` mutation returns a `MutationPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `AcceptPendingStaffInviteData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface AcceptPendingStaffInviteData {
  affectedRows?: number | null;
}
```
### Using `AcceptPendingStaffInvite`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, acceptPendingStaffInvite, AcceptPendingStaffInviteVariables } from '@money-rank/dataconnect';

// The `AcceptPendingStaffInvite` mutation requires an argument of type `AcceptPendingStaffInviteVariables`:
const acceptPendingStaffInviteVars: AcceptPendingStaffInviteVariables = {
  uid: ..., 
};

// Call the `acceptPendingStaffInvite()` function to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await acceptPendingStaffInvite(acceptPendingStaffInviteVars);
// Variables can be defined inline as well.
const { data } = await acceptPendingStaffInvite({ uid: ..., });

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await acceptPendingStaffInvite(dataConnect, acceptPendingStaffInviteVars);

console.log(data.affectedRows);

// Or, you can use the `Promise` API.
acceptPendingStaffInvite(acceptPendingStaffInviteVars).then((response) => {
  const data = response.data;
  console.log(data.affectedRows);
});
```

### Using `AcceptPendingStaffInvite`'s `MutationRef` function

```typescript
import { getDataConnect, executeMutation } from 'firebase/data-connect';
import { connectorConfig, acceptPendingStaffInviteRef, AcceptPendingStaffInviteVariables } from '@money-rank/dataconnect';

// The `AcceptPendingStaffInvite` mutation requires an argument of type `AcceptPendingStaffInviteVariables`:
const acceptPendingStaffInviteVars: AcceptPendingStaffInviteVariables = {
  uid: ..., 
};

// Call the `acceptPendingStaffInviteRef()` function to get a reference to the mutation.
const ref = acceptPendingStaffInviteRef(acceptPendingStaffInviteVars);
// Variables can be defined inline as well.
const ref = acceptPendingStaffInviteRef({ uid: ..., });

// You can also pass in a `DataConnect` instance to the `MutationRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = acceptPendingStaffInviteRef(dataConnect, acceptPendingStaffInviteVars);

// Call `executeMutation()` on the reference to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeMutation(ref);

console.log(data.affectedRows);

// Or, you can use the `Promise` API.
executeMutation(ref).then((response) => {
  const data = response.data;
  console.log(data.affectedRows);
});
```

## AdminCreateSchool
You can execute the `AdminCreateSchool` mutation using the following action shortcut function, or by calling `executeMutation()` after calling the following `MutationRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
adminCreateSchool(vars: AdminCreateSchoolVariables): MutationPromise<AdminCreateSchoolData, AdminCreateSchoolVariables>;

interface AdminCreateSchoolRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (vars: AdminCreateSchoolVariables): MutationRef<AdminCreateSchoolData, AdminCreateSchoolVariables>;
}
export const adminCreateSchoolRef: AdminCreateSchoolRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `MutationRef` function.
```typescript
adminCreateSchool(dc: DataConnect, vars: AdminCreateSchoolVariables): MutationPromise<AdminCreateSchoolData, AdminCreateSchoolVariables>;

interface AdminCreateSchoolRef {
  ...
  (dc: DataConnect, vars: AdminCreateSchoolVariables): MutationRef<AdminCreateSchoolData, AdminCreateSchoolVariables>;
}
export const adminCreateSchoolRef: AdminCreateSchoolRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the adminCreateSchoolRef:
```typescript
const name = adminCreateSchoolRef.operationName;
console.log(name);
```

### Variables
The `AdminCreateSchool` mutation requires an argument of type `AdminCreateSchoolVariables`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:

```typescript
export interface AdminCreateSchoolVariables {
  schoolId: UUIDString;
  name: string;
  city?: string | null;
  state?: string | null;
  actorUid: string;
}
```
### Return Type
Recall that executing the `AdminCreateSchool` mutation returns a `MutationPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `AdminCreateSchoolData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface AdminCreateSchoolData {
  createdSchool?: unknown | null;
}
```
### Using `AdminCreateSchool`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, adminCreateSchool, AdminCreateSchoolVariables } from '@money-rank/dataconnect';

// The `AdminCreateSchool` mutation requires an argument of type `AdminCreateSchoolVariables`:
const adminCreateSchoolVars: AdminCreateSchoolVariables = {
  schoolId: ..., 
  name: ..., 
  city: ..., // optional
  state: ..., // optional
  actorUid: ..., 
};

// Call the `adminCreateSchool()` function to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await adminCreateSchool(adminCreateSchoolVars);
// Variables can be defined inline as well.
const { data } = await adminCreateSchool({ schoolId: ..., name: ..., city: ..., state: ..., actorUid: ..., });

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await adminCreateSchool(dataConnect, adminCreateSchoolVars);

console.log(data.createdSchool);

// Or, you can use the `Promise` API.
adminCreateSchool(adminCreateSchoolVars).then((response) => {
  const data = response.data;
  console.log(data.createdSchool);
});
```

### Using `AdminCreateSchool`'s `MutationRef` function

```typescript
import { getDataConnect, executeMutation } from 'firebase/data-connect';
import { connectorConfig, adminCreateSchoolRef, AdminCreateSchoolVariables } from '@money-rank/dataconnect';

// The `AdminCreateSchool` mutation requires an argument of type `AdminCreateSchoolVariables`:
const adminCreateSchoolVars: AdminCreateSchoolVariables = {
  schoolId: ..., 
  name: ..., 
  city: ..., // optional
  state: ..., // optional
  actorUid: ..., 
};

// Call the `adminCreateSchoolRef()` function to get a reference to the mutation.
const ref = adminCreateSchoolRef(adminCreateSchoolVars);
// Variables can be defined inline as well.
const ref = adminCreateSchoolRef({ schoolId: ..., name: ..., city: ..., state: ..., actorUid: ..., });

// You can also pass in a `DataConnect` instance to the `MutationRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = adminCreateSchoolRef(dataConnect, adminCreateSchoolVars);

// Call `executeMutation()` on the reference to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeMutation(ref);

console.log(data.createdSchool);

// Or, you can use the `Promise` API.
executeMutation(ref).then((response) => {
  const data = response.data;
  console.log(data.createdSchool);
});
```

## AdminUpdateSchool
You can execute the `AdminUpdateSchool` mutation using the following action shortcut function, or by calling `executeMutation()` after calling the following `MutationRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
adminUpdateSchool(vars: AdminUpdateSchoolVariables): MutationPromise<AdminUpdateSchoolData, AdminUpdateSchoolVariables>;

interface AdminUpdateSchoolRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (vars: AdminUpdateSchoolVariables): MutationRef<AdminUpdateSchoolData, AdminUpdateSchoolVariables>;
}
export const adminUpdateSchoolRef: AdminUpdateSchoolRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `MutationRef` function.
```typescript
adminUpdateSchool(dc: DataConnect, vars: AdminUpdateSchoolVariables): MutationPromise<AdminUpdateSchoolData, AdminUpdateSchoolVariables>;

interface AdminUpdateSchoolRef {
  ...
  (dc: DataConnect, vars: AdminUpdateSchoolVariables): MutationRef<AdminUpdateSchoolData, AdminUpdateSchoolVariables>;
}
export const adminUpdateSchoolRef: AdminUpdateSchoolRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the adminUpdateSchoolRef:
```typescript
const name = adminUpdateSchoolRef.operationName;
console.log(name);
```

### Variables
The `AdminUpdateSchool` mutation requires an argument of type `AdminUpdateSchoolVariables`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:

```typescript
export interface AdminUpdateSchoolVariables {
  schoolId: UUIDString;
  name: string;
  city?: string | null;
  state?: string | null;
  active: boolean;
}
```
### Return Type
Recall that executing the `AdminUpdateSchool` mutation returns a `MutationPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `AdminUpdateSchoolData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface AdminUpdateSchoolData {
  updatedSchool?: unknown | null;
}
```
### Using `AdminUpdateSchool`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, adminUpdateSchool, AdminUpdateSchoolVariables } from '@money-rank/dataconnect';

// The `AdminUpdateSchool` mutation requires an argument of type `AdminUpdateSchoolVariables`:
const adminUpdateSchoolVars: AdminUpdateSchoolVariables = {
  schoolId: ..., 
  name: ..., 
  city: ..., // optional
  state: ..., // optional
  active: ..., 
};

// Call the `adminUpdateSchool()` function to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await adminUpdateSchool(adminUpdateSchoolVars);
// Variables can be defined inline as well.
const { data } = await adminUpdateSchool({ schoolId: ..., name: ..., city: ..., state: ..., active: ..., });

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await adminUpdateSchool(dataConnect, adminUpdateSchoolVars);

console.log(data.updatedSchool);

// Or, you can use the `Promise` API.
adminUpdateSchool(adminUpdateSchoolVars).then((response) => {
  const data = response.data;
  console.log(data.updatedSchool);
});
```

### Using `AdminUpdateSchool`'s `MutationRef` function

```typescript
import { getDataConnect, executeMutation } from 'firebase/data-connect';
import { connectorConfig, adminUpdateSchoolRef, AdminUpdateSchoolVariables } from '@money-rank/dataconnect';

// The `AdminUpdateSchool` mutation requires an argument of type `AdminUpdateSchoolVariables`:
const adminUpdateSchoolVars: AdminUpdateSchoolVariables = {
  schoolId: ..., 
  name: ..., 
  city: ..., // optional
  state: ..., // optional
  active: ..., 
};

// Call the `adminUpdateSchoolRef()` function to get a reference to the mutation.
const ref = adminUpdateSchoolRef(adminUpdateSchoolVars);
// Variables can be defined inline as well.
const ref = adminUpdateSchoolRef({ schoolId: ..., name: ..., city: ..., state: ..., active: ..., });

// You can also pass in a `DataConnect` instance to the `MutationRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = adminUpdateSchoolRef(dataConnect, adminUpdateSchoolVars);

// Call `executeMutation()` on the reference to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeMutation(ref);

console.log(data.updatedSchool);

// Or, you can use the `Promise` API.
executeMutation(ref).then((response) => {
  const data = response.data;
  console.log(data.updatedSchool);
});
```

## AdminAssignTeacher
You can execute the `AdminAssignTeacher` mutation using the following action shortcut function, or by calling `executeMutation()` after calling the following `MutationRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
adminAssignTeacher(vars: AdminAssignTeacherVariables): MutationPromise<AdminAssignTeacherData, AdminAssignTeacherVariables>;

interface AdminAssignTeacherRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (vars: AdminAssignTeacherVariables): MutationRef<AdminAssignTeacherData, AdminAssignTeacherVariables>;
}
export const adminAssignTeacherRef: AdminAssignTeacherRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `MutationRef` function.
```typescript
adminAssignTeacher(dc: DataConnect, vars: AdminAssignTeacherVariables): MutationPromise<AdminAssignTeacherData, AdminAssignTeacherVariables>;

interface AdminAssignTeacherRef {
  ...
  (dc: DataConnect, vars: AdminAssignTeacherVariables): MutationRef<AdminAssignTeacherData, AdminAssignTeacherVariables>;
}
export const adminAssignTeacherRef: AdminAssignTeacherRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the adminAssignTeacherRef:
```typescript
const name = adminAssignTeacherRef.operationName;
console.log(name);
```

### Variables
The `AdminAssignTeacher` mutation requires an argument of type `AdminAssignTeacherVariables`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:

```typescript
export interface AdminAssignTeacherVariables {
  inviteId: UUIDString;
  email: string;
  schoolId: UUIDString;
  actorUid: string;
}
```
### Return Type
Recall that executing the `AdminAssignTeacher` mutation returns a `MutationPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `AdminAssignTeacherData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface AdminAssignTeacherData {
  affectedRows?: number | null;
}
```
### Using `AdminAssignTeacher`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, adminAssignTeacher, AdminAssignTeacherVariables } from '@money-rank/dataconnect';

// The `AdminAssignTeacher` mutation requires an argument of type `AdminAssignTeacherVariables`:
const adminAssignTeacherVars: AdminAssignTeacherVariables = {
  inviteId: ..., 
  email: ..., 
  schoolId: ..., 
  actorUid: ..., 
};

// Call the `adminAssignTeacher()` function to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await adminAssignTeacher(adminAssignTeacherVars);
// Variables can be defined inline as well.
const { data } = await adminAssignTeacher({ inviteId: ..., email: ..., schoolId: ..., actorUid: ..., });

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await adminAssignTeacher(dataConnect, adminAssignTeacherVars);

console.log(data.affectedRows);

// Or, you can use the `Promise` API.
adminAssignTeacher(adminAssignTeacherVars).then((response) => {
  const data = response.data;
  console.log(data.affectedRows);
});
```

### Using `AdminAssignTeacher`'s `MutationRef` function

```typescript
import { getDataConnect, executeMutation } from 'firebase/data-connect';
import { connectorConfig, adminAssignTeacherRef, AdminAssignTeacherVariables } from '@money-rank/dataconnect';

// The `AdminAssignTeacher` mutation requires an argument of type `AdminAssignTeacherVariables`:
const adminAssignTeacherVars: AdminAssignTeacherVariables = {
  inviteId: ..., 
  email: ..., 
  schoolId: ..., 
  actorUid: ..., 
};

// Call the `adminAssignTeacherRef()` function to get a reference to the mutation.
const ref = adminAssignTeacherRef(adminAssignTeacherVars);
// Variables can be defined inline as well.
const ref = adminAssignTeacherRef({ inviteId: ..., email: ..., schoolId: ..., actorUid: ..., });

// You can also pass in a `DataConnect` instance to the `MutationRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = adminAssignTeacherRef(dataConnect, adminAssignTeacherVars);

// Call `executeMutation()` on the reference to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeMutation(ref);

console.log(data.affectedRows);

// Or, you can use the `Promise` API.
executeMutation(ref).then((response) => {
  const data = response.data;
  console.log(data.affectedRows);
});
```

## AdminRevokeTeacher
You can execute the `AdminRevokeTeacher` mutation using the following action shortcut function, or by calling `executeMutation()` after calling the following `MutationRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
adminRevokeTeacher(vars: AdminRevokeTeacherVariables): MutationPromise<AdminRevokeTeacherData, AdminRevokeTeacherVariables>;

interface AdminRevokeTeacherRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (vars: AdminRevokeTeacherVariables): MutationRef<AdminRevokeTeacherData, AdminRevokeTeacherVariables>;
}
export const adminRevokeTeacherRef: AdminRevokeTeacherRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `MutationRef` function.
```typescript
adminRevokeTeacher(dc: DataConnect, vars: AdminRevokeTeacherVariables): MutationPromise<AdminRevokeTeacherData, AdminRevokeTeacherVariables>;

interface AdminRevokeTeacherRef {
  ...
  (dc: DataConnect, vars: AdminRevokeTeacherVariables): MutationRef<AdminRevokeTeacherData, AdminRevokeTeacherVariables>;
}
export const adminRevokeTeacherRef: AdminRevokeTeacherRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the adminRevokeTeacherRef:
```typescript
const name = adminRevokeTeacherRef.operationName;
console.log(name);
```

### Variables
The `AdminRevokeTeacher` mutation requires an argument of type `AdminRevokeTeacherVariables`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:

```typescript
export interface AdminRevokeTeacherVariables {
  uid: string;
}
```
### Return Type
Recall that executing the `AdminRevokeTeacher` mutation returns a `MutationPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `AdminRevokeTeacherData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface AdminRevokeTeacherData {
  affectedRows?: number | null;
}
```
### Using `AdminRevokeTeacher`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, adminRevokeTeacher, AdminRevokeTeacherVariables } from '@money-rank/dataconnect';

// The `AdminRevokeTeacher` mutation requires an argument of type `AdminRevokeTeacherVariables`:
const adminRevokeTeacherVars: AdminRevokeTeacherVariables = {
  uid: ..., 
};

// Call the `adminRevokeTeacher()` function to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await adminRevokeTeacher(adminRevokeTeacherVars);
// Variables can be defined inline as well.
const { data } = await adminRevokeTeacher({ uid: ..., });

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await adminRevokeTeacher(dataConnect, adminRevokeTeacherVars);

console.log(data.affectedRows);

// Or, you can use the `Promise` API.
adminRevokeTeacher(adminRevokeTeacherVars).then((response) => {
  const data = response.data;
  console.log(data.affectedRows);
});
```

### Using `AdminRevokeTeacher`'s `MutationRef` function

```typescript
import { getDataConnect, executeMutation } from 'firebase/data-connect';
import { connectorConfig, adminRevokeTeacherRef, AdminRevokeTeacherVariables } from '@money-rank/dataconnect';

// The `AdminRevokeTeacher` mutation requires an argument of type `AdminRevokeTeacherVariables`:
const adminRevokeTeacherVars: AdminRevokeTeacherVariables = {
  uid: ..., 
};

// Call the `adminRevokeTeacherRef()` function to get a reference to the mutation.
const ref = adminRevokeTeacherRef(adminRevokeTeacherVars);
// Variables can be defined inline as well.
const ref = adminRevokeTeacherRef({ uid: ..., });

// You can also pass in a `DataConnect` instance to the `MutationRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = adminRevokeTeacherRef(dataConnect, adminRevokeTeacherVars);

// Call `executeMutation()` on the reference to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeMutation(ref);

console.log(data.affectedRows);

// Or, you can use the `Promise` API.
executeMutation(ref).then((response) => {
  const data = response.data;
  console.log(data.affectedRows);
});
```

## AdminDeleteStaffInvite
You can execute the `AdminDeleteStaffInvite` mutation using the following action shortcut function, or by calling `executeMutation()` after calling the following `MutationRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
adminDeleteStaffInvite(vars: AdminDeleteStaffInviteVariables): MutationPromise<AdminDeleteStaffInviteData, AdminDeleteStaffInviteVariables>;

interface AdminDeleteStaffInviteRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (vars: AdminDeleteStaffInviteVariables): MutationRef<AdminDeleteStaffInviteData, AdminDeleteStaffInviteVariables>;
}
export const adminDeleteStaffInviteRef: AdminDeleteStaffInviteRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `MutationRef` function.
```typescript
adminDeleteStaffInvite(dc: DataConnect, vars: AdminDeleteStaffInviteVariables): MutationPromise<AdminDeleteStaffInviteData, AdminDeleteStaffInviteVariables>;

interface AdminDeleteStaffInviteRef {
  ...
  (dc: DataConnect, vars: AdminDeleteStaffInviteVariables): MutationRef<AdminDeleteStaffInviteData, AdminDeleteStaffInviteVariables>;
}
export const adminDeleteStaffInviteRef: AdminDeleteStaffInviteRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the adminDeleteStaffInviteRef:
```typescript
const name = adminDeleteStaffInviteRef.operationName;
console.log(name);
```

### Variables
The `AdminDeleteStaffInvite` mutation requires an argument of type `AdminDeleteStaffInviteVariables`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:

```typescript
export interface AdminDeleteStaffInviteVariables {
  inviteId: UUIDString;
}
```
### Return Type
Recall that executing the `AdminDeleteStaffInvite` mutation returns a `MutationPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `AdminDeleteStaffInviteData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface AdminDeleteStaffInviteData {
  affectedRows?: number | null;
}
```
### Using `AdminDeleteStaffInvite`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, adminDeleteStaffInvite, AdminDeleteStaffInviteVariables } from '@money-rank/dataconnect';

// The `AdminDeleteStaffInvite` mutation requires an argument of type `AdminDeleteStaffInviteVariables`:
const adminDeleteStaffInviteVars: AdminDeleteStaffInviteVariables = {
  inviteId: ..., 
};

// Call the `adminDeleteStaffInvite()` function to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await adminDeleteStaffInvite(adminDeleteStaffInviteVars);
// Variables can be defined inline as well.
const { data } = await adminDeleteStaffInvite({ inviteId: ..., });

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await adminDeleteStaffInvite(dataConnect, adminDeleteStaffInviteVars);

console.log(data.affectedRows);

// Or, you can use the `Promise` API.
adminDeleteStaffInvite(adminDeleteStaffInviteVars).then((response) => {
  const data = response.data;
  console.log(data.affectedRows);
});
```

### Using `AdminDeleteStaffInvite`'s `MutationRef` function

```typescript
import { getDataConnect, executeMutation } from 'firebase/data-connect';
import { connectorConfig, adminDeleteStaffInviteRef, AdminDeleteStaffInviteVariables } from '@money-rank/dataconnect';

// The `AdminDeleteStaffInvite` mutation requires an argument of type `AdminDeleteStaffInviteVariables`:
const adminDeleteStaffInviteVars: AdminDeleteStaffInviteVariables = {
  inviteId: ..., 
};

// Call the `adminDeleteStaffInviteRef()` function to get a reference to the mutation.
const ref = adminDeleteStaffInviteRef(adminDeleteStaffInviteVars);
// Variables can be defined inline as well.
const ref = adminDeleteStaffInviteRef({ inviteId: ..., });

// You can also pass in a `DataConnect` instance to the `MutationRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = adminDeleteStaffInviteRef(dataConnect, adminDeleteStaffInviteVars);

// Call `executeMutation()` on the reference to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeMutation(ref);

console.log(data.affectedRows);

// Or, you can use the `Promise` API.
executeMutation(ref).then((response) => {
  const data = response.data;
  console.log(data.affectedRows);
});
```

## AdminSetUserSchool
You can execute the `AdminSetUserSchool` mutation using the following action shortcut function, or by calling `executeMutation()` after calling the following `MutationRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
adminSetUserSchool(vars: AdminSetUserSchoolVariables): MutationPromise<AdminSetUserSchoolData, AdminSetUserSchoolVariables>;

interface AdminSetUserSchoolRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (vars: AdminSetUserSchoolVariables): MutationRef<AdminSetUserSchoolData, AdminSetUserSchoolVariables>;
}
export const adminSetUserSchoolRef: AdminSetUserSchoolRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `MutationRef` function.
```typescript
adminSetUserSchool(dc: DataConnect, vars: AdminSetUserSchoolVariables): MutationPromise<AdminSetUserSchoolData, AdminSetUserSchoolVariables>;

interface AdminSetUserSchoolRef {
  ...
  (dc: DataConnect, vars: AdminSetUserSchoolVariables): MutationRef<AdminSetUserSchoolData, AdminSetUserSchoolVariables>;
}
export const adminSetUserSchoolRef: AdminSetUserSchoolRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the adminSetUserSchoolRef:
```typescript
const name = adminSetUserSchoolRef.operationName;
console.log(name);
```

### Variables
The `AdminSetUserSchool` mutation requires an argument of type `AdminSetUserSchoolVariables`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:

```typescript
export interface AdminSetUserSchoolVariables {
  uid: string;
  schoolId?: UUIDString | null;
}
```
### Return Type
Recall that executing the `AdminSetUserSchool` mutation returns a `MutationPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `AdminSetUserSchoolData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface AdminSetUserSchoolData {
  updatedUser?: unknown | null;
}
```
### Using `AdminSetUserSchool`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, adminSetUserSchool, AdminSetUserSchoolVariables } from '@money-rank/dataconnect';

// The `AdminSetUserSchool` mutation requires an argument of type `AdminSetUserSchoolVariables`:
const adminSetUserSchoolVars: AdminSetUserSchoolVariables = {
  uid: ..., 
  schoolId: ..., // optional
};

// Call the `adminSetUserSchool()` function to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await adminSetUserSchool(adminSetUserSchoolVars);
// Variables can be defined inline as well.
const { data } = await adminSetUserSchool({ uid: ..., schoolId: ..., });

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await adminSetUserSchool(dataConnect, adminSetUserSchoolVars);

console.log(data.updatedUser);

// Or, you can use the `Promise` API.
adminSetUserSchool(adminSetUserSchoolVars).then((response) => {
  const data = response.data;
  console.log(data.updatedUser);
});
```

### Using `AdminSetUserSchool`'s `MutationRef` function

```typescript
import { getDataConnect, executeMutation } from 'firebase/data-connect';
import { connectorConfig, adminSetUserSchoolRef, AdminSetUserSchoolVariables } from '@money-rank/dataconnect';

// The `AdminSetUserSchool` mutation requires an argument of type `AdminSetUserSchoolVariables`:
const adminSetUserSchoolVars: AdminSetUserSchoolVariables = {
  uid: ..., 
  schoolId: ..., // optional
};

// Call the `adminSetUserSchoolRef()` function to get a reference to the mutation.
const ref = adminSetUserSchoolRef(adminSetUserSchoolVars);
// Variables can be defined inline as well.
const ref = adminSetUserSchoolRef({ uid: ..., schoolId: ..., });

// You can also pass in a `DataConnect` instance to the `MutationRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = adminSetUserSchoolRef(dataConnect, adminSetUserSchoolVars);

// Call `executeMutation()` on the reference to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeMutation(ref);

console.log(data.updatedUser);

// Or, you can use the `Promise` API.
executeMutation(ref).then((response) => {
  const data = response.data;
  console.log(data.updatedUser);
});
```

## AssignStudentSchoolFromWorkshop
You can execute the `AssignStudentSchoolFromWorkshop` mutation using the following action shortcut function, or by calling `executeMutation()` after calling the following `MutationRef` function, both of which are defined in [dataconnect-sdk/index.d.ts](./index.d.ts):
```typescript
assignStudentSchoolFromWorkshop(vars: AssignStudentSchoolFromWorkshopVariables): MutationPromise<AssignStudentSchoolFromWorkshopData, AssignStudentSchoolFromWorkshopVariables>;

interface AssignStudentSchoolFromWorkshopRef {
  ...
  /* Allow users to create refs without passing in DataConnect */
  (vars: AssignStudentSchoolFromWorkshopVariables): MutationRef<AssignStudentSchoolFromWorkshopData, AssignStudentSchoolFromWorkshopVariables>;
}
export const assignStudentSchoolFromWorkshopRef: AssignStudentSchoolFromWorkshopRef;
```
You can also pass in a `DataConnect` instance to the action shortcut function or `MutationRef` function.
```typescript
assignStudentSchoolFromWorkshop(dc: DataConnect, vars: AssignStudentSchoolFromWorkshopVariables): MutationPromise<AssignStudentSchoolFromWorkshopData, AssignStudentSchoolFromWorkshopVariables>;

interface AssignStudentSchoolFromWorkshopRef {
  ...
  (dc: DataConnect, vars: AssignStudentSchoolFromWorkshopVariables): MutationRef<AssignStudentSchoolFromWorkshopData, AssignStudentSchoolFromWorkshopVariables>;
}
export const assignStudentSchoolFromWorkshopRef: AssignStudentSchoolFromWorkshopRef;
```

If you need the name of the operation without creating a ref, you can retrieve the operation name by calling the `operationName` property on the assignStudentSchoolFromWorkshopRef:
```typescript
const name = assignStudentSchoolFromWorkshopRef.operationName;
console.log(name);
```

### Variables
The `AssignStudentSchoolFromWorkshop` mutation requires an argument of type `AssignStudentSchoolFromWorkshopVariables`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:

```typescript
export interface AssignStudentSchoolFromWorkshopVariables {
  uid: string;
}
```
### Return Type
Recall that executing the `AssignStudentSchoolFromWorkshop` mutation returns a `MutationPromise` that resolves to an object with a `data` property.

The `data` property is an object of type `AssignStudentSchoolFromWorkshopData`, which is defined in [dataconnect-sdk/index.d.ts](./index.d.ts). It has the following fields:
```typescript
export interface AssignStudentSchoolFromWorkshopData {
  affectedRows?: number | null;
}
```
### Using `AssignStudentSchoolFromWorkshop`'s action shortcut function

```typescript
import { getDataConnect } from 'firebase/data-connect';
import { connectorConfig, assignStudentSchoolFromWorkshop, AssignStudentSchoolFromWorkshopVariables } from '@money-rank/dataconnect';

// The `AssignStudentSchoolFromWorkshop` mutation requires an argument of type `AssignStudentSchoolFromWorkshopVariables`:
const assignStudentSchoolFromWorkshopVars: AssignStudentSchoolFromWorkshopVariables = {
  uid: ..., 
};

// Call the `assignStudentSchoolFromWorkshop()` function to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await assignStudentSchoolFromWorkshop(assignStudentSchoolFromWorkshopVars);
// Variables can be defined inline as well.
const { data } = await assignStudentSchoolFromWorkshop({ uid: ..., });

// You can also pass in a `DataConnect` instance to the action shortcut function.
const dataConnect = getDataConnect(connectorConfig);
const { data } = await assignStudentSchoolFromWorkshop(dataConnect, assignStudentSchoolFromWorkshopVars);

console.log(data.affectedRows);

// Or, you can use the `Promise` API.
assignStudentSchoolFromWorkshop(assignStudentSchoolFromWorkshopVars).then((response) => {
  const data = response.data;
  console.log(data.affectedRows);
});
```

### Using `AssignStudentSchoolFromWorkshop`'s `MutationRef` function

```typescript
import { getDataConnect, executeMutation } from 'firebase/data-connect';
import { connectorConfig, assignStudentSchoolFromWorkshopRef, AssignStudentSchoolFromWorkshopVariables } from '@money-rank/dataconnect';

// The `AssignStudentSchoolFromWorkshop` mutation requires an argument of type `AssignStudentSchoolFromWorkshopVariables`:
const assignStudentSchoolFromWorkshopVars: AssignStudentSchoolFromWorkshopVariables = {
  uid: ..., 
};

// Call the `assignStudentSchoolFromWorkshopRef()` function to get a reference to the mutation.
const ref = assignStudentSchoolFromWorkshopRef(assignStudentSchoolFromWorkshopVars);
// Variables can be defined inline as well.
const ref = assignStudentSchoolFromWorkshopRef({ uid: ..., });

// You can also pass in a `DataConnect` instance to the `MutationRef` function.
const dataConnect = getDataConnect(connectorConfig);
const ref = assignStudentSchoolFromWorkshopRef(dataConnect, assignStudentSchoolFromWorkshopVars);

// Call `executeMutation()` on the reference to execute the mutation.
// You can use the `await` keyword to wait for the promise to resolve.
const { data } = await executeMutation(ref);

console.log(data.affectedRows);

// Or, you can use the `Promise` API.
executeMutation(ref).then((response) => {
  const data = response.data;
  console.log(data.affectedRows);
});
```

