#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.EnterpriseBaseInfoDTO import EnterpriseBaseInfoDTO
from alipay.aop.api.domain.EnterpriseProfilesDTO import EnterpriseProfilesDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEcEnterpriseRegisterinviteCreateModel(AlipayModel):
    base_info: Optional[EnterpriseBaseInfoDTO] = None
    identity: Optional[str] = None
    identity_open_id: Optional[str] = None
    identity_type: Optional[str] = None
    out_biz_no: Optional[str] = None
    profiles: Optional[EnterpriseProfilesDTO] = None
    register_mode: Optional[str] = None
    sign_fund_way: Optional[str] = None
