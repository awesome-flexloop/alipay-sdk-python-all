#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.FsAuthorizationInfoForm import FsAuthorizationInfoForm
from alipay.aop.api.domain.FsFundInfoForm import FsFundInfoForm
from alipay.aop.api.domain.FsFundRelationGroupForm import FsFundRelationGroupForm
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingBenefitaccountAccountCreateModel(AlipayModel):
    authorization_info: Optional[FsAuthorizationInfoForm] = None
    biz_from: Optional[str] = None
    biz_identity: Optional[str] = None
    biz_no: Optional[str] = None
    effective_time: Optional[str] = None
    expired_time: Optional[str] = None
    fund_infos: Optional[List[FsFundInfoForm]] = None
    fund_relation_groups: Optional[List[FsFundRelationGroupForm]] = None
    mnotify_url: Optional[str] = None
    name: Optional[str] = None
    publisher_user_id: Optional[str] = None
    verify_id: Optional[str] = None
