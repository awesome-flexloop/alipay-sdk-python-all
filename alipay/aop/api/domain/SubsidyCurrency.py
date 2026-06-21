#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SubsidyCurrency(AlipayModel):
    currency_code: Optional[str] = None
    default_fraction_digits: Optional[str] = None
    numeric_code: Optional[str] = None
