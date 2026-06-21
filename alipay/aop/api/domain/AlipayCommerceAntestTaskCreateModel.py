#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceAntestTaskCreateModel(AlipayModel):
    alipay_version: Optional[str] = None
    app_code: Optional[str] = None
    app_version: Optional[str] = None
    case_list: Optional[str] = None
    device_strategy: Optional[str] = None
    mock_group_id: Optional[str] = None
    product_code: Optional[str] = None
    test_strategy: Optional[str] = None
