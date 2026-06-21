#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class InstallmentIntDiscountModel(AlipayModel):
    has_int_discount: Optional[str] = None
    has_int_free: Optional[str] = None
    install_num: Optional[str] = None
