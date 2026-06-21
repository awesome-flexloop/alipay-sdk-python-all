#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceSportsUsergameDataSyncModel(AlipayModel):
    game_id: Optional[str] = None
    open_id: Optional[str] = None
    out_user_game_no: Optional[str] = None
    source_id: Optional[str] = None
    status: Optional[str] = None
    user_game_data_id_list: Optional[str] = None
    user_game_id: Optional[str] = None
    user_id: Optional[str] = None
