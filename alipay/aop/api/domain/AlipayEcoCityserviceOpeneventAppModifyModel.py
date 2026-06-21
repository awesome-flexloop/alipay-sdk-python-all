#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayEcoCityserviceOpeneventAppModifyModel(AlipayModel):
    app_code: Optional[str] = None
    biz_code: Optional[str] = None
    change_field_list: Optional[str] = None
    service_desc: Optional[str] = None
    service_func: Optional[str] = None
    service_guide: Optional[str] = None
    service_name: Optional[str] = None
    service_snapshot: Optional[str] = None
    service_template_config: Optional[str] = None
    service_type: Optional[str] = None
    service_url: Optional[str] = None
    service_videos: Optional[str] = None
