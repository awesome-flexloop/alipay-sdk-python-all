#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class OrderElectronicReceipt(AlipayModel):
    download_url: Optional[str] = None
    error_message: Optional[str] = None
    status: Optional[str] = None
