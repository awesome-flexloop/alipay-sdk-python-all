#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ReliableEnterpriseBaseInfoDTO import ReliableEnterpriseBaseInfoDTO
from alipay.aop.api.domain.ReliableEnterpriseProfilesDTO import ReliableEnterpriseProfilesDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEcEnterpriseReliableCreateModel(AlipayModel):
    base_info: Optional[ReliableEnterpriseBaseInfoDTO] = None
    identity: Optional[str] = None
    identity_open_id: Optional[str] = None
    identity_type: Optional[str] = None
    out_biz_no: Optional[str] = None
    profiles: Optional[ReliableEnterpriseProfilesDTO] = None
