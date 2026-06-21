#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.DataSecCheckContent import DataSecCheckContent
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiMarketingDataMallCheckGetModel(AlipayModel):
    check_contents: Optional[List[DataSecCheckContent]] = None
    data_source: Optional[str] = None
