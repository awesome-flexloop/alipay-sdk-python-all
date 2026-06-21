#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.IndrAddress import IndrAddress
from alipay.aop.api.domain.IndrFileInfo import IndrFileInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOverseasOpenIndrbeneficiaryApplyModel(AlipayModel):
    address: Optional[IndrAddress] = None
    beneficiary_abb_name: Optional[str] = None
    beneficiary_local_name: Optional[str] = None
    beneficiary_name: Optional[str] = None
    beneficiary_sub_type: Optional[str] = None
    beneficiary_type: Optional[str] = None
    email: Optional[str] = None
    file_list: Optional[List[IndrFileInfo]] = None
    phone_number: Optional[str] = None
    remark: Optional[str] = None
    scene_type: Optional[str] = None
    websites: Optional[str] = None
