#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AACProspectFlashSaleResult import AACProspectFlashSaleResult
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class SceneResult(AlipayModel):
    aac_prospect_flash_sale: Optional[AACProspectFlashSaleResult] = None
