#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.ConversionData import ConversionData
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayDataDataserviceAdConversionUploadModel(AlipayModel):
    biz_token: Optional[str] = None
    conversion_data_list: Optional[List[ConversionData]] = None
