#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ExtContext(AlipayModel):
    ebank_form: Optional[str] = None
    return_message: Optional[str] = None
