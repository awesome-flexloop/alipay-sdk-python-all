#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalFractalRagsearchQueryModel(AlipayModel):
    access_key: Optional[str] = None
    extra_params: Optional[str] = None
    max_results: Optional[str] = None
    query: Optional[str] = None
