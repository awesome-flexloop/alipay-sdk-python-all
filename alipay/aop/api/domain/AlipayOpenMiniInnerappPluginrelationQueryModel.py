#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniInnerappPluginrelationQueryModel(AlipayModel):
    mini_app_id_list: Optional[str] = None
    page_num: Optional[str] = None
    page_size: Optional[str] = None
    plugin_id: Optional[str] = None
    plugin_relation_status_list: Optional[str] = None
    run_model_type: Optional[str] = None
    show_beta_info: Optional[str] = None
