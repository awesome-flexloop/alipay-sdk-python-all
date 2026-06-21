#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayUserDtbankcustActivityQueryModel(AlipayModel):
    activity_type_list: Optional[str] = None
    bank_card_type_list: Optional[str] = None
    bank_inst_id_list: Optional[str] = None
    discount_use_scene_map_string: Optional[str] = None
    last_activity_id: Optional[str] = None
    limit: Optional[str] = None
    pid_set: Optional[str] = None
    source: Optional[str] = None
    sub_source: Optional[str] = None
    user_id: Optional[str] = None
