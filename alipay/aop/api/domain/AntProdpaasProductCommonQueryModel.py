#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ProductVOOptions import ProductVOOptions
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntProdpaasProductCommonQueryModel(AlipayModel):
    product_code: Optional[str] = None
    product_options: Optional[ProductVOOptions] = None
    product_version: Optional[str] = None
