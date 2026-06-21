#!/usr/bin/env python3
# -*- coding: utf-8 -*-
from dataclasses import dataclass
from typing import Optional

from alipay.aop.api.util.AlipayModel import AlipayModel

@dataclass
class QueryObArtifactListDTO(AlipayModel):
    artifact_version: Optional[str] = None
    boss_code: Optional[str] = None
    boss_id: Optional[str] = None
    download_url: Optional[str] = None
    fullname: Optional[str] = None
    project_name: Optional[str] = None
    size: Optional[str] = None
    unique_data_key: Optional[str] = None
    use_type_str: Optional[str] = None
    version_tag_str: Optional[str] = None
