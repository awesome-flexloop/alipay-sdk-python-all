#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.MorphoMiniMeta import MorphoMiniMeta
from alipay.aop.api.domain.MorphoUser import MorphoUser
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class MorphoAppItem(AlipayModel):
    gmt_modified: Optional[str] = None
    id: Optional[str] = None
    mini_meta: Optional[MorphoMiniMeta] = None
    online_state: Optional[str] = None
    owner: Optional[MorphoUser] = None
    status: Optional[str] = None
    title: Optional[str] = None
    type: Optional[str] = None
