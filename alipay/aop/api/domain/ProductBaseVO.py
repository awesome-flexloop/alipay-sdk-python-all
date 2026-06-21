#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ProductBaseVO(AlipayModel):
    biz_status: Optional[str] = None
    is_combinate: Optional[str] = None
    prod_env: Optional[str] = None
    prod_name: Optional[str] = None
    prod_template_code: Optional[str] = None
    prod_template_version: Optional[str] = None
    prod_type: Optional[str] = None
    prod_version: Optional[str] = None
    status: Optional[str] = None
    std_prod_code: Optional[str] = None
    std_prod_version: Optional[str] = None
