#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AntMerchantExpandClassificationCreateormodifyModel(AlipayModel):
    classification_key: Optional[str] = None
    classification_value: Optional[str] = None
    target_id: Optional[str] = None
    target_type: Optional[str] = None
