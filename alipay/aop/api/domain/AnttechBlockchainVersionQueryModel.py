#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechBlockchainVersionQueryModel(AlipayModel):
    business_id: Optional[str] = None
    end_time: Optional[str] = None
    is_troop: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    product_id: Optional[str] = None
    product_line_id: Optional[str] = None
    project_name: Optional[str] = None
    start_time: Optional[str] = None
    version_num: Optional[str] = None
