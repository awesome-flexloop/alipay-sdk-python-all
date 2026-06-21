#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDigitalmgmtEcmcoreDataarchivesCreateModel(AlipayModel):
    business_code: Optional[str] = None
    checksum: Optional[str] = None
    checksum_type: Optional[str] = None
    data_desc: Optional[str] = None
    data_id: Optional[str] = None
    data_path: Optional[str] = None
    system_code: Optional[str] = None
    system_heading: Optional[str] = None
    unit_code: Optional[str] = None
    unit_heading: Optional[str] = None
