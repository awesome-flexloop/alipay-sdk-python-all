#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.AuthorizeDetailDTO import AuthorizeDetailDTO
from alipay.aop.api.domain.AuthorizedRuleDTO import AuthorizedRuleDTO
from alipay.aop.api.domain.DepositForm import DepositForm
from alipay.aop.api.domain.FundPlanForm import FundPlanForm
from alipay.aop.api.domain.InviteMemberForm import InviteMemberForm
from alipay.aop.api.domain.JointAccountQuotaDTO import JointAccountQuotaDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundJointaccountSignModel(AlipayModel):
    account_name: Optional[str] = None
    account_quota: Optional[List[JointAccountQuotaDTO]] = None
    authorized_detail_list: Optional[List[AuthorizeDetailDTO]] = None
    authorized_rule: Optional[AuthorizedRuleDTO] = None
    biz_scene: Optional[str] = None
    channel: Optional[str] = None
    deposit: Optional[DepositForm] = None
    fund_plan: Optional[FundPlanForm] = None
    identity: Optional[str] = None
    identity_type: Optional[str] = None
    invitee_list: Optional[List[InviteMemberForm]] = None
    name: Optional[str] = None
    open_timeout: Optional[str] = None
    out_biz_no: Optional[str] = None
    out_entity_id: Optional[str] = None
    out_source: Optional[str] = None
    product_code: Optional[str] = None
