#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AnttechMorseDataserviceInsurancestatusQueryModel(AlipayModel):
    id_card_sha_256: Optional[str] = None
