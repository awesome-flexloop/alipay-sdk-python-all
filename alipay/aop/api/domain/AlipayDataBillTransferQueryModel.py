#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataBillTransferQueryModel(AlipayModel):
    end_time: Optional[str] = None
    page_no: Optional[str] = None
    page_size: Optional[str] = None
    start_time: Optional[str] = None
    type: Optional[str] = None
