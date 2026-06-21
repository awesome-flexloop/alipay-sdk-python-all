#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayContentCommercialCollectioncontentInfoModifyModel(AlipayModel):
    collection_id: Optional[str] = None
    content_id: Optional[str] = None
    jump_url: Optional[str] = None
