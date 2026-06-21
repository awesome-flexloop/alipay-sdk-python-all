#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEbppIndustryKmsPubkeyQueryModel(AlipayModel):
    biz_type: Optional[str] = None
    cert_no_hash: Optional[str] = None
    cert_type: Optional[str] = None
    sub_biz_type: Optional[str] = None
