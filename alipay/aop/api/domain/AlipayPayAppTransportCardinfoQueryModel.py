#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPayAppTransportCardinfoQueryModel(AlipayModel):
    command: Optional[str] = None
    encoded_cipher: Optional[str] = None
    k_version: Optional[str] = None
    tid_cipher: Optional[str] = None
