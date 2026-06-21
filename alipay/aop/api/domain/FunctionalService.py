#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OrderExtInfo import OrderExtInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class FunctionalService(AlipayModel):
    content: Optional[str] = None
    ext_info: Optional[List[OrderExtInfo]] = None
    function_code: Optional[str] = None
    function_name: Optional[str] = None
    function_type: Optional[str] = None
    function_url: Optional[str] = None
    memo: Optional[str] = None
