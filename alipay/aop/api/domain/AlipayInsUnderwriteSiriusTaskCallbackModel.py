#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayInsUnderwriteSiriusTaskCallbackModel(AlipayModel):
    biz_id: Optional[str] = None
    ch_info: Optional[str] = None
    channel_code: Optional[str] = None
    code: Optional[str] = None
    ext: Optional[str] = None
    file_id: Optional[str] = None
    load_test: Optional[str] = None
    log_file_id: Optional[str] = None
    message: Optional[str] = None
    mode_code: Optional[str] = None
    msg: Optional[str] = None
    op_token: Optional[str] = None
    payload: Optional[str] = None
    payload_template_std_content: Optional[str] = None
    retry_times: Optional[str] = None
    scene_code: Optional[str] = None
    sirius_app_id: Optional[str] = None
    sirius_code: Optional[str] = None
    sirius_env: Optional[str] = None
    sirius_source: Optional[str] = None
    site_user_id: Optional[str] = None
    source_file_id: Optional[str] = None
    task_payload: Optional[str] = None
