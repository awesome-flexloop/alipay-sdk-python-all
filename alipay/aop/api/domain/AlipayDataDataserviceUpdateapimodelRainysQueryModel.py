#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataserviceUpdateapimodelRainysQueryModel(AlipayModel):
    array_tc_1: Optional[str] = None
    rainy_test: Optional[str] = None
