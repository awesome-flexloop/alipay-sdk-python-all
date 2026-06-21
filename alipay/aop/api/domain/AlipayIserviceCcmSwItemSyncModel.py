#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.ItemGwDTO import ItemGwDTO
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayIserviceCcmSwItemSyncModel(AlipayModel):
    library_id: Optional[str] = None
    lists: Optional[ItemGwDTO] = None
    syn_id: Optional[str] = None
