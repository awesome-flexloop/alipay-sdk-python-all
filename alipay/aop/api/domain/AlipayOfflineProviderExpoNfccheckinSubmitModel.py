#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOfflineProviderExpoNfccheckinSubmitModel(AlipayModel):
    activity_code: Optional[str] = None
    check_place: Optional[str] = None
    check_template_type: Optional[str] = None
    external_place_mark: Optional[str] = None
    open_id: Optional[str] = None
    request_src: Optional[str] = None
    solution_config_code: Optional[str] = None
    trade_no: Optional[str] = None
    user_id: Optional[str] = None
