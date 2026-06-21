#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.CollectReceiptOpenApiDTO import CollectReceiptOpenApiDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CollectReceiptOpenApiPageDTO(AlipayModel):
    current_page: Optional[str] = None
    datas: Optional[CollectReceiptOpenApiDTO] = None
    page_size: Optional[str] = None
    total_count: Optional[str] = None
