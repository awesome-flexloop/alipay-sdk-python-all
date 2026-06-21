#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class KoubeiRetailInstanceTransferModel(AlipayModel):
    instance_id_list: Optional[str] = None
    instance_type: Optional[str] = None
