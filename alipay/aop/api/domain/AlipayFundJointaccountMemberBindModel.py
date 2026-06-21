#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.IdentityVerifiedInfoDTO import IdentityVerifiedInfoDTO
from alipay.aop.api.domain.InviteMemberBusinessParamsDTO import InviteMemberBusinessParamsDTO
from alipay.aop.api.domain.JointAccountQuotaDTO import JointAccountQuotaDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayFundJointaccountMemberBindModel(AlipayModel):
    account_id: Optional[str] = None
    account_quota: Optional[JointAccountQuotaDTO] = None
    agreement_no: Optional[str] = None
    agreement_sign_info: Optional[str] = None
    biz_scene: Optional[str] = None
    business_params: Optional[InviteMemberBusinessParamsDTO] = None
    identity: Optional[str] = None
    identity_type: Optional[str] = None
    identity_verified_info: Optional[IdentityVerifiedInfoDTO] = None
    name: Optional[str] = None
    product_code: Optional[str] = None
