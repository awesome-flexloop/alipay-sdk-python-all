#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniModelQueryModel(AlipayModel):
    app_info_modified: Optional[str] = None
    app_version_modified: Optional[str] = None
    deploy_package_modified: Optional[str] = None
    deploy_window_modified: Optional[str] = None
    inst_code: Optional[str] = None
    load_test: Optional[str] = None
    mini_app_id: Optional[str] = None
    mini_app_version_modified: Optional[str] = None
