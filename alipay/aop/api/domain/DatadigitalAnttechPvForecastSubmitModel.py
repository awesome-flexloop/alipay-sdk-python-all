#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class DatadigitalAnttechPvForecastSubmitModel(AlipayModel):
    agreement_code: Optional[str] = None
    future_date: Optional[str] = None
    history_date: Optional[str] = None
    history_value: Optional[str] = None
    latitude: Optional[str] = None
    longitude: Optional[str] = None
    request_id: Optional[str] = None
