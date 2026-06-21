#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class UserOnlineGameDataInfo(AlipayModel):
    end_time: Optional[str] = None
    out_user_game_no: Optional[str] = None
    start_time: Optional[str] = None
    user_data_calory: Optional[str] = None
    user_data_seconds: Optional[str] = None
    user_data_speed: Optional[str] = None
    user_data_sports_type: Optional[str] = None
    user_data_unit: Optional[str] = None
    user_data_value: Optional[str] = None
    user_game_data_id: Optional[str] = None
    user_game_id: Optional[str] = None
