#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlCollectionReceiveBaseInfoDTO(AlipayModel):
    collection_title: Optional[str] = None
    memo: Optional[str] = None
    order_id: Optional[str] = None
    source_sys: Optional[str] = None
    template_id: Optional[str] = None
