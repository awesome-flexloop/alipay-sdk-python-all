#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional, List

from alipay.aop.api.domain.OnlineGameEventInfo import OnlineGameEventInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceSportsOnlinegameGameSyncModel(AlipayModel):
    biz_type: Optional[str] = None
    desc: Optional[str] = None
    detail_url: Optional[str] = None
    end_time: Optional[str] = None
    env: Optional[str] = None
    game_id: Optional[str] = None
    game_progress_unit: Optional[str] = None
    game_progress_value: Optional[str] = None
    medal_image: Optional[str] = None
    name: Optional[str] = None
    online_game_event_list: Optional[List[OnlineGameEventInfo]] = None
    out_game_no: Optional[str] = None
    poster_url: Optional[str] = None
    product_id: Optional[str] = None
    sports_data_limit_count: Optional[str] = None
    sports_data_source: Optional[str] = None
    sports_data_type: Optional[str] = None
    sports_type: Optional[str] = None
    start_time: Optional[str] = None
    status: Optional[str] = None
    sub_biz_type: Optional[str] = None
    tag_list: Optional[str] = None
    user_join_end_time: Optional[str] = None
    user_join_start_time: Optional[str] = None
