#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayCommerceMedicalLargermodelSessionQueryModel(AlipayModel):
    agent_param: Optional[str] = None
    app_type: Optional[str] = None
    chat_id: Optional[str] = None
    city_code: Optional[str] = None
    city_name: Optional[str] = None
    latitude: Optional[str] = None
    longitude: Optional[str] = None
    open_id: Optional[str] = None
    org_id: Optional[str] = None
    out_user_id: Optional[str] = None
    outer_user_type: Optional[str] = None
    pre_intention: Optional[str] = None
    query: Optional[str] = None
    query_type: Optional[str] = None
    scene_code: Optional[str] = None
    session_id: Optional[str] = None
