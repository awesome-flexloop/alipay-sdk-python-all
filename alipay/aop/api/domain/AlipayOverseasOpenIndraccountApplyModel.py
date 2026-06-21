#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.IndrAddress import IndrAddress
from alipay.aop.api.domain.IndrFileInfo import IndrFileInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOverseasOpenIndraccountApplyModel(AlipayModel):
    account_abb_name: Optional[str] = None
    account_address: Optional[IndrAddress] = None
    account_name: Optional[str] = None
    account_type: Optional[str] = None
    bank_address: Optional[IndrAddress] = None
    bank_name: Optional[str] = None
    beneficiary_id: Optional[str] = None
    currency: Optional[str] = None
    file_list: Optional[List[IndrFileInfo]] = None
    iban: Optional[str] = None
    number: Optional[str] = None
    remark: Optional[str] = None
    scene_type: Optional[str] = None
    sort_code: Optional[str] = None
    swift_code: Optional[str] = None
    websites: Optional[str] = None
