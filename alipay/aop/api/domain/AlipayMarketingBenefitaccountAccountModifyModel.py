#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.FsFundInfoForm import FsFundInfoForm
from alipay.aop.api.domain.FsFundRelationGroupForm import FsFundRelationGroupForm
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayMarketingBenefitaccountAccountModifyModel(AlipayModel):
    benefit_account_no: Optional[str] = None
    biz_no: Optional[str] = None
    fund_infos: Optional[List[FsFundInfoForm]] = None
    fund_relation_groups: Optional[List[FsFundRelationGroupForm]] = None
    publisher_user_id: Optional[str] = None
