#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoEprintPrinterAddModel(AlipayModel):
    client_id: Optional[str] = None
    client_secret: Optional[str] = None
    eprint_token: Optional[str] = None
    machine_code: Optional[str] = None
    msign: Optional[str] = None
    phone: Optional[str] = None
    print_name: Optional[str] = None
