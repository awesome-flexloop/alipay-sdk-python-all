#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceSportsOnlinegameUsergamedataQueryModel(AlipayModel):
    open_id: Optional[str] = None
    out_user_game_no: Optional[str] = None
    page_index: Optional[str] = None
    page_size: Optional[str] = None
    user_game_id: Optional[str] = None
    user_id: Optional[str] = None
