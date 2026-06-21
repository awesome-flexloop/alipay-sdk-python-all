#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class UserOnlineGameInfo(AlipayModel):
    game_id: Optional[str] = None
    gmt_complete: Optional[str] = None
    gmt_join: Optional[str] = None
    out_game_no: Optional[str] = None
    out_user_game_no: Optional[str] = None
    status: Optional[str] = None
    user_game_id: Optional[str] = None
    user_game_plate: Optional[str] = None
    user_join_type: Optional[str] = None
    user_name: Optional[str] = None
    user_online_detail_url: Optional[str] = None
    user_progress_game_unit: Optional[str] = None
    user_progress_game_value: Optional[str] = None
