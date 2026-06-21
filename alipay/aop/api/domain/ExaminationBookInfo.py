#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class ExaminationBookInfo(AlipayModel):
    book_end_time: Optional[str] = None
    book_start_time: Optional[str] = None
    gender: Optional[str] = None
    id_card: Optional[str] = None
    id_type: Optional[str] = None
    name: Optional[str] = None
    phone: Optional[str] = None
    store_address: Optional[str] = None
    store_name: Optional[str] = None
    time: Optional[str] = None
