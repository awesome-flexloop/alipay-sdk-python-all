#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceRetailBenefitQueryModel(AlipayModel):
    activity_id: Optional[str] = None
    activity_name_pattern: Optional[str] = None
    activity_source: Optional[str] = None
    activity_type: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    status: Optional[str] = None
