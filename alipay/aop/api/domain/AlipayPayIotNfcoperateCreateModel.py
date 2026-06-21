#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayPayIotNfcoperateCreateModel(AlipayModel):
    device_ids: Optional[str] = None
    end_time: Optional[str] = None
    img_url: Optional[str] = None
    merchant_id: Optional[str] = None
    operator: Optional[str] = None
    poster_name: Optional[str] = None
    start_time: Optional[str] = None
