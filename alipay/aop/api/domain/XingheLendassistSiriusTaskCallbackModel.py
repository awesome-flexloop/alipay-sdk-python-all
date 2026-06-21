#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class XingheLendassistSiriusTaskCallbackModel(AlipayModel):
    apply_no: Optional[str] = None
    apply_status: Optional[str] = None
    biz_id: Optional[str] = None
    channel_code: Optional[str] = None
    encrypted: Optional[str] = None
    file_id: Optional[str] = None
    mode_code: Optional[str] = None
    out_biz_no: Optional[str] = None
    payload: Optional[str] = None
    request_id: Optional[str] = None
    retry_times: Optional[str] = None
    scene_code: Optional[str] = None
    sirius_app_id: Optional[str] = None
    sirius_env: Optional[str] = None
    site_user_id: Optional[str] = None
    source_file_id: Optional[str] = None
    task_payload: Optional[str] = None
