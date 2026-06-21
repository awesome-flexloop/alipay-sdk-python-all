#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class CaSystemMainBodyRequest(AlipayModel):
    key_word: Optional[str] = None
    key_word_type: Optional[str] = None
    kw_index: Optional[str] = None
    main_body_model: Optional[str] = None
    pos_page: Optional[str] = None
    pos_x: Optional[str] = None
    pos_y: Optional[str] = None
