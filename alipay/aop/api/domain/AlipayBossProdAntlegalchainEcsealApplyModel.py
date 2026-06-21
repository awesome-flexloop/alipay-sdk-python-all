#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayBossProdAntlegalchainEcsealApplyModel(AlipayModel):
    bas_data_id: Optional[str] = None
    biz_unique_id: Optional[str] = None
    file_name: Optional[str] = None
    file_uniq_id: Optional[str] = None
    notify_emails: Optional[str] = None
    request_app_name: Optional[str] = None
    request_time_stamp: Optional[str] = None
    request_token: Optional[str] = None
    task_owner_email: Optional[str] = None
    task_owner_name: Optional[str] = None
    task_owner_no: Optional[str] = None
