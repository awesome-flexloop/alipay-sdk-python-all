#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenSpNfcorderTagsignCheckavailableModel(AlipayModel):
    open_tag_id: Optional[str] = None
    signature: Optional[str] = None
