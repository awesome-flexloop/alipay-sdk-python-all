#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class RiskInfoDetail(AlipayModel):
    consistency_id: Optional[str] = None
    dialog_index: Optional[str] = None
    hit_word: Optional[str] = None
    hit_word_index: Optional[str] = None
    hit_word_type: Optional[str] = None
    new_picture_frame: Optional[str] = None
    picture_frame: Optional[str] = None
