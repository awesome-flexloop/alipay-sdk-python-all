#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayContentCommercialStoreitemBatchcreateModel(AlipayModel):
    item_id_list: Optional[str] = None
    pid: Optional[str] = None
