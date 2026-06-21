#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.domain.AuditLicenseInfo import AuditLicenseInfo
from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class AlipayOpenMiniInnerversionBuildauditSubmitModel(AlipayModel):
    app_category_ids: Optional[str] = None
    app_desc: Optional[str] = None
    app_english_name: Optional[str] = None
    app_logo: Optional[str] = None
    app_name: Optional[str] = None
    app_origin: Optional[str] = None
    app_slogan: Optional[str] = None
    app_version: Optional[str] = None
    build_ext: Optional[str] = None
    bundle_id: Optional[str] = None
    isv_app_id: Optional[str] = None
    license_info: Optional[AuditLicenseInfo] = None
    mini_app_id: Optional[str] = None
    mini_category_ids: Optional[str] = None
    pid: Optional[str] = None
    region_type: Optional[str] = None
    screen_shot_list: Optional[str] = None
    service_phone: Optional[str] = None
    special_license_pic_list: Optional[str] = None
    template_id: Optional[str] = None
    template_version: Optional[str] = None
    version_desc: Optional[str] = None
