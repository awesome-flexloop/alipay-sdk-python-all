#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniInnerappPluginservicePublishModel(AlipayModel):
    ability_type_list: Optional[str] = None
    app_logo: Optional[str] = None
    app_origin: Optional[str] = None
    description: Optional[str] = None
    detail_for_client: Optional[str] = None
    detail_for_pc: Optional[str] = None
    mini_app_id: Optional[str] = None
    sell_crowd: Optional[str] = None
    show_type: Optional[str] = None
    title: Optional[str] = None
    visit_url_for_pc: Optional[str] = None
