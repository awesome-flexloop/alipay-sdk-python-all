#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceEducatePlaceInfoBatchqueryModel(AlipayModel):
    inst_id: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    parent_id: Optional[str] = None
    parent_name: Optional[str] = None
    place_label: Optional[str] = None
    place_name: Optional[str] = None
