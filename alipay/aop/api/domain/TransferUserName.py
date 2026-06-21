#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class TransferUserName(AlipayModel):
    first_name: Optional[str] = None
    full_name: Optional[str] = None
    last_name: Optional[str] = None
    middle_name: Optional[str] = None
    native_name: Optional[str] = None
